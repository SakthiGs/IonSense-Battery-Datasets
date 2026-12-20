"""Weekly check that each dataset's data link still works.

Reads docs/datasets.json, requests every dataset URL and writes
docs/link_status.json. Results:

  ok          the page or file answered normally
  unverified  the site refused automated checks (403, 429, bot protection),
              so the link could not be confirmed either way
  failing     not found, gone, server error, or no response; a dataset is
              only reported as broken after failing two checks in a row

A dataset is only called broken when its own link failed and the site it lives on
answered us. When a whole host goes silent, every link on it fails at once, and
blaming each dataset would be wrong: six records once read "broken" because
batteryarchive.org stopped answering on one day. So any host with a silent link is
probed at its root, and if the root is silent too the host is recorded as
unreachable and its datasets stay unverified, with their failure counts untouched.

If nothing at all answered, the checker itself is offline. It then writes nothing
and exits non-zero, rather than marking every dataset in the catalogue broken.

Run: python scripts/check_dataset_links.py
     python scripts/check_dataset_links.py --self-test   (no network)
"""
import json
import socket
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

DOCS = Path("docs")
OUT = DOCS / "link_status.json"
TIMEOUT = 25
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; IonSense-link-check/1.0; +https://github.com/SakthiGs/IonSense-Battery-Datasets)",
    "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
}
BLOCKED = {401, 403, 405, 406, 429, 451}
BOT_WALL = ("anubis", "checking your browser", "captcha", "cf-chl", "access denied")


def check(url):
    """Return (result, http_code, final_url)."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=HEADERS, method=method)
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                code = r.status
                if method == "GET":
                    head = r.read(4096).decode("utf-8", "ignore").lower()
                    if any(w in head for w in BOT_WALL):
                        return "unverified", code, r.geturl()
                return "ok", code, r.geturl()
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 404, 405, 501):
                continue  # some servers reject HEAD; retry with GET
            if e.code in BLOCKED:
                return "unverified", e.code, url
            return "failing", e.code, url
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as e:
            if method == "HEAD":
                continue
            return "failing", None, url
    return "failing", None, url


def host_of(url):
    parts = urlsplit(url)
    return (parts.scheme or "https") + "://" + parts.netloc.lower()


def probe_host(host):
    """Did the host answer anything at all? A 403 or a 404 is an answer; silence is not."""
    try:
        req = urllib.request.Request(host + "/", headers=HEADERS, method="GET")
        with urllib.request.urlopen(req, timeout=TIMEOUT):
            return True
    except urllib.error.HTTPError:
        return True
    except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, ValueError):
        return False


def silent_hosts(results, probe=probe_host):
    """Hosts that gave no answer for any of their links and none at their root either."""
    by_host = {}
    for _, url, result, code, _ in results:
        host = host_of(url)
        answered = result != "failing" or code is not None
        by_host[host] = by_host.get(host, True) and answered
    candidates = sorted(h for h, answered in by_host.items() if not answered)
    return {h for h in candidates if not probe(h)}


def entries(results, previous, today, unreachable):
    """Fold this run's results into the stored status of every dataset."""
    out = {}
    for ds_id, url, result, code, final in results:
        prev = previous.get(ds_id, {})
        host = host_of(url)
        if result == "failing" and host in unreachable:
            # The host went quiet, so this link was never really tested. Say so, and
            # leave the failure count where it was: we learned nothing about this record.
            entry = {
                "url": url,
                "status": "unverified",
                "reason": "host_unreachable",
                "host": host,
                "http": code,
                "consecutive_failures": prev.get("consecutive_failures", 0),
                "checked": today,
                "last_ok": prev.get("last_ok"),
            }
            out[ds_id] = entry
            continue
        fails = prev.get("consecutive_failures", 0) + 1 if result == "failing" else 0
        status = result
        reason = None
        if result == "failing":
            status = "broken" if fails >= 2 else "unverified"
            reason = "no_response" if code is None else "http_" + str(code)
        elif result == "unverified":
            reason = "blocked"
        entry = {
            "url": url,
            "status": status,  # ok | unverified | broken
            "http": code,
            "consecutive_failures": fails,
            "checked": today,
            "last_ok": today if result == "ok" else prev.get("last_ok"),
        }
        if reason:
            entry["reason"] = reason
        if final and final != url:
            entry["redirects_to"] = final
        out[ds_id] = entry
    return out


def self_test():
    """Exercise the host rules with fixed results and no network."""
    today, prev = "2026-12-20", {
        "a": {"consecutive_failures": 1, "last_ok": "2026-11-15"},
        "b": {"consecutive_failures": 1, "last_ok": "2026-11-15"},
        "d": {"consecutive_failures": 1, "last_ok": "2026-12-01"},
    }
    results = [
        ("a", "https://host-down.example/one", "failing", None, None),
        ("b", "https://host-down.example/two", "failing", None, None),
        ("c", "https://host-up.example/fine", "ok", 200, None),
        ("d", "https://host-up.example/gone", "failing", 404, None),
        ("e", "https://walled.example/x", "unverified", 403, None),
    ]
    quiet = silent_hosts(results, probe=lambda h: h != "https://host-down.example")
    assert quiet == {"https://host-down.example"}, quiet
    out = entries(results, prev, today, quiet)
    # A silent host never makes a dataset broken, and never moves its failure count.
    for k in ("a", "b"):
        assert out[k]["status"] == "unverified", out[k]
        assert out[k]["reason"] == "host_unreachable", out[k]
        assert out[k]["consecutive_failures"] == 1, out[k]
        assert out[k]["last_ok"] == "2026-11-15", out[k]
    # A host that answers still reports a dead link, on the second failure.
    assert out["d"]["status"] == "broken" and out["d"]["consecutive_failures"] == 2, out["d"]
    assert out["d"]["reason"] == "http_404", out["d"]
    assert out["c"]["status"] == "ok" and out["c"]["last_ok"] == today, out["c"]
    assert out["e"]["status"] == "unverified" and out["e"]["reason"] == "blocked", out["e"]
    # One silent host among several does not stop the run; see main() for the all-silent case.
    assert silent_hosts(results, probe=lambda h: True) == set()
    print("check_dataset_links self-test passed: host outages do not mark datasets broken.")


def main():
    datasets = json.loads((DOCS / "datasets.json").read_text(encoding="utf-8"))
    try:
        previous = json.loads(OUT.read_text(encoding="utf-8")).get("datasets", {})
    except Exception:
        previous = {}
    targets = [(d["id"], d["url"].strip()) for d in datasets if isinstance(d.get("url"), str) and d["url"].strip().startswith("http")]
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda t: (t[0], t[1], *check(t[1])), targets))

    today = date.today().isoformat()
    if not any(result == "ok" for _, _, result, _, _ in results):
        print("Nothing answered: the checker has no working network. Statuses left untouched.", file=sys.stderr)
        return 1

    unreachable = silent_hosts(results)
    out = entries(results, previous, today, unreachable)

    summary = {s: sum(1 for e in out.values() if e["status"] == s) for s in ("ok", "unverified", "broken")}
    OUT.write_text(json.dumps({
        "updated": today,
        "note": "Weekly automated check of each dataset's data link. 'unverified' means the link could not be confirmed either way: the site blocks automated checks, or its host did not answer us at all. 'broken' means the host answered and this link failed two checks in a row.",
        "summary": summary,
        "unreachable_hosts": {h: today for h in sorted(unreachable)},
        "datasets": out,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(out)} links: {summary}")
    if unreachable:
        print("Hosts that did not answer (their datasets stay unverified): " + ", ".join(sorted(unreachable)))
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        raise SystemExit(main())
