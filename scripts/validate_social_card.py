"""Keep the shared banner honest about the catalogue it describes.

battery_banner.svg states how many resources and categories IonSense holds, and the
tally for every category. docs/social-card.png is rendered from it and is what
LinkedIn, Slack and the rest show when someone shares a link. An image cannot be
corrected by whoever reads it, so when the catalogue moves and the banner does not,
this fails rather than letting a wrong number travel.

Re-render after editing the banner:
    rsvg-convert -w 1200 -h 600 -b white battery_banner.svg -o docs/social-card.png

Run: python scripts/validate_social_card.py
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "battery_banner.svg"
CARD = ROOT / "docs" / "social-card.png"
DATASETS = ROOT / "docs" / "datasets.json"


def texts(svg):
    return [t.strip() for t in re.findall(r">([^<>]*)</text>", svg)]


def main():
    records = json.loads(DATASETS.read_text(encoding="utf-8"))
    svg = SVG.read_text(encoding="utf-8")
    nodes = texts(svg)
    errors = []

    if not CARD.is_file():
        errors.append("docs/social-card.png is missing; render it from the banner.")

    counts = Counter(r["category"] for r in records)
    # The banner prints a count immediately before the name of each category it shows.
    for i, node in enumerate(nodes):
        if not node.isdigit() or i + 1 >= len(nodes):
            continue
        label = " ".join(n for n in nodes[i + 1:i + 3] if n and not n.isdigit())
        match = [c for c in counts if label and c.lower().startswith(nodes[i + 1].strip().lower()[:9])]
        if len(match) == 1:
            actual = counts[match[0]]
            if int(node) != actual:
                errors.append(f"Banner says {node} for {match[0]}, catalogue has {actual}.")

    stated = [int(n) for n in nodes if n.isdigit()]
    if len(records) not in stated:
        errors.append(f"Banner does not state the catalogue size, {len(records)} resources.")
    if len(counts) not in stated:
        errors.append(f"Banner does not state the number of categories, {len(counts)}.")

    if errors:
        print("Social card is out of step with the catalogue:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        print("\nUpdate battery_banner.svg, then re-render docs/social-card.png.", file=sys.stderr)
        return 1
    print(f"Social card agrees with the catalogue: {len(records)} resources, {len(counts)} categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
