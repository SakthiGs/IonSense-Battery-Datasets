#!/usr/bin/env python3
"""Fill each tool's licence, language and last-push from its host's API.

Hand-entered licences go stale and nobody notices, which is the failure this
catalogue exists to avoid. These fields are therefore never written by hand:
they are machine-read here and stamped with the date and the endpoint they came
from. A repository the API cannot reach keeps its previous values and is marked
stale rather than quietly blanked.

Runs in CI, where both api.github.com and gitlab.com are reachable.

GitHub reports a real SPDX identifier. GitLab reports a licence key from the same
licensee list but no SPDX field, and the key does not convert: upper-casing
"apache-2.0" gives "APACHE-2.0", which is not the SPDX id "Apache-2.0". Rather
than manufacture an identifier, a GitLab licence is recorded under license_name
exactly as the host names it, and license_spdx is left empty.
"""
import json, os, sys, urllib.request, urllib.error, urllib.parse, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "docs/tools.json"
TODAY = datetime.date.today().isoformat()
doc = json.loads(PATH.read_text(encoding="utf-8"))

token = os.environ.get("GITHUB_TOKEN", "")
headers = {"Accept": "application/vnd.github+json", "User-Agent": "ionsense-tools"}
if token:
    headers["Authorization"] = f"Bearer {token}"


def api(owner_repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{owner_repo}", headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def gitlab_api(project_path):
    slug = urllib.parse.quote(project_path, safe="")
    url = f"https://gitlab.com/api/v4/projects/{slug}?license=true"
    req = urllib.request.Request(url, headers={"User-Agent": "ionsense-tools"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return url, json.loads(r.read().decode("utf-8"))


ok = stale = skipped = 0
for t in doc["tools"]:
    repo = t.get("repo", "")
    if "gitlab.com/" in repo:
        path = repo.split("gitlab.com/", 1)[1].strip("/")
        try:
            url, d = gitlab_api(path)
        except Exception as exc:                              # noqa: BLE001
            md = t.setdefault("repo_metadata", {})
            md["status"] = "stale"
            md["last_error"] = f"{type(exc).__name__} on {TODAY}"
            stale += 1
            print(f"  stale  {t['id']}: {exc}")
            continue
        t["repo_metadata"] = {
            "status": "verified",
            "checked_on": TODAY,
            "source": url,
            "license_spdx": None,
            "license_name": (d.get("license") or {}).get("name"),
            "language": None,
            "pushed_at": (d.get("last_activity_at") or "")[:10],
            "archived": bool(d.get("archived")),
            "stars": d.get("star_count"),
        }
        ok += 1
        print(f"  ok     {t['id']}: {t['repo_metadata']['license_name']} · "
              f"gitlab · active {t['repo_metadata']['pushed_at']}")
        continue
    if "github.com/" not in repo:
        t.setdefault("repo_metadata", {})["status"] = "not_github"
        skipped += 1
        continue
    slug = repo.split("github.com/", 1)[1].strip("/")
    try:
        d = api(slug)
    except Exception as exc:                                  # noqa: BLE001
        md = t.setdefault("repo_metadata", {})
        md["status"] = "stale"
        md["last_error"] = f"{type(exc).__name__} on {TODAY}"
        stale += 1
        print(f"  stale  {t['id']}: {exc}")
        continue
    t["repo_metadata"] = {
        "status": "verified",
        "checked_on": TODAY,
        "source": f"https://api.github.com/repos/{slug}",
        "license_spdx": (d.get("license") or {}).get("spdx_id"),
        "language": d.get("language"),
        "pushed_at": (d.get("pushed_at") or "")[:10],
        "archived": bool(d.get("archived")),
        "stars": d.get("stargazers_count"),
    }
    ok += 1
    print(f"  ok     {t['id']}: {t['repo_metadata']['license_spdx']} · "
          f"{t['repo_metadata']['language']} · pushed {t['repo_metadata']['pushed_at']}")

if ok == 0 and stale:
    print("No repository could be read; writing nothing.")
    sys.exit(1)

doc["generated_on"] = TODAY
PATH.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{ok} verified, {stale} stale, {skipped} not on GitHub.")
