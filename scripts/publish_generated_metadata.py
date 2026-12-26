"""Safely publish generated IonSense metadata when other commits reach main.

Usage:
  python scripts/publish_generated_metadata.py \
      docs/whats_new.json "Update what's new" scripts/build_whats_new.py

  python scripts/publish_generated_metadata.py "Update dataset release dates" \
      --output docs/release_dates.json --output docs/datasets --output docs/sitemap.xml \
      --rerun scripts/update_release_dates.py --rerun scripts/build_seo_pages.mjs

The generators have already run once in preceding workflow steps. If another
writer moves main before the push, fetch the latest main, discard ONLY the
temporary GitHub Actions checkout, rerun every generator in order, then retry.
Never force-push or resolve generated conflicts by selecting stale content.

The second form exists because a generated page is only correct for the data it
was built from. When a bot changes data that the pages are built from, the pages
have to move in the same commit, or main carries pages that disagree with the
catalogue until someone notices a red check.
"""
import subprocess
import sys
import time
from pathlib import Path

MAX_ATTEMPTS = 5


def run(*args, check=True):
    p = subprocess.run(args, capture_output=True, text=True)
    if p.stdout.strip():
        print(p.stdout.rstrip(), flush=True)
    if p.stderr.strip():
        print(p.stderr.rstrip(), file=sys.stderr, flush=True)
    if check and p.returncode:
        raise RuntimeError(f"{' '.join(args)} exited with status {p.returncode}")
    return p


ALLOWED_OUTPUTS = (
    "docs/whats_new.json", "docs/release_dates.json", "docs/visitors.json", "docs/feed.xml",
    "docs/datasets", "docs/research", "docs/sitemap.xml", "docs/catalogue.css",
)
ALLOWED_GENERATORS = (
    "scripts/build_whats_new.py", "scripts/update_release_dates.py", "scripts/fetch_ga_visitors.py",
    "scripts/build_seo_pages.mjs",
)


def parse_args(argv):
    """Both call shapes: the original three positionals, or a message with flags."""
    if len(argv) == 3 and not any(a.startswith("--") for a in argv):
        output, message, script = argv
        return message, [output], [script]
    if not argv or argv[0].startswith("--"):
        raise SystemExit(
            "Usage: publish_generated_metadata.py MESSAGE --output PATH [--output PATH ...] "
            "--rerun SCRIPT [--rerun SCRIPT ...]"
        )
    message, rest = argv[0], argv[1:]
    outputs, generators = [], []
    while rest:
        flag, rest = rest[0], rest[1:]
        if not rest:
            raise SystemExit(f"{flag} needs a value.")
        value, rest = rest[0], rest[1:]
        if flag == "--output":
            outputs.append(value)
        elif flag == "--rerun":
            generators.append(value)
        else:
            raise SystemExit(f"Unknown option: {flag}")
    if not outputs or not generators:
        raise SystemExit("At least one --output and one --rerun are required.")
    return message, outputs, generators


def rerun(script):
    if script.endswith(".mjs"):
        run("node", script)
    else:
        run(sys.executable, script)


def main():
    message, outputs, generators = parse_args(sys.argv[1:])
    for output in outputs:
        if output not in ALLOWED_OUTPUTS:
            raise SystemExit("Refusing to publish an unexpected output path: " + output)
        if not Path(output).exists():
            raise SystemExit(f"Generated output missing: {output}")
    for script in generators:
        if script not in ALLOWED_GENERATORS:
            raise SystemExit("Refusing to run an unexpected generator: " + script)
    shown = ", ".join(outputs)

    run("git", "config", "user.name", "github-actions[bot]")
    run("git", "config", "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"Publish {shown}: attempt {attempt}/{MAX_ATTEMPTS}", flush=True)
        if attempt > 1:
            # A concurrent writer advanced main. Regenerate from its actual
            # content instead of rebasing a possibly conflicting snapshot. Every
            # generator runs again, in the order given, so pages built from the
            # refreshed data go out with it.
            run("git", "fetch", "origin",
                "+refs/heads/main:refs/remotes/origin/main")
            run("git", "reset", "--hard", "refs/remotes/origin/main")
            for script in generators:
                rerun(script)

        run("git", "add", "--", *outputs)
        changed = run("git", "diff", "--cached", "--quiet", check=False)
        if changed.returncode == 0:
            print(f"No changes to publish in {shown}.", flush=True)
            return
        if changed.returncode != 1:
            raise RuntimeError("git diff --cached failed.")

        run("git", "commit", "-m", message)
        pushed = run("git", "push", "origin", "HEAD:refs/heads/main", check=False)
        if pushed.returncode == 0:
            print(f"Published {shown}.", flush=True)
            return
        if attempt < MAX_ATTEMPTS:
            print("main moved or push was rejected; rebuilding on current main.",
                  flush=True)
            time.sleep(min(attempt * 2, 8))

    raise SystemExit(
        f"Failed to publish {shown} after {MAX_ATTEMPTS} attempts. "
        "No force push attempted."
    )


if __name__ == "__main__":
    main()
