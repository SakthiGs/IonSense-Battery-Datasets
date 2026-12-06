# IonSense search discovery

Run `node scripts/build_seo_pages.mjs` after editing `docs/datasets.json`, and commit the generated `docs/datasets/`, `docs/catalogue.css` and `docs/sitemap.xml` alongside the catalogue. Run `node scripts/build_seo_pages.mjs --check` to verify exact reproducibility. If a record is removed, explicitly review and remove its obsolete generated directory first. Stable record IDs are public URLs; avoid renaming them.

The GitHub Pages project lives at `/IonSense-Battery-Datasets/`. Submit `https://sakthigs.github.io/IonSense-Battery-Datasets/sitemap.xml` to Google Search Console using a verified URL-prefix property. A robots.txt file within this project directory would not act as the host-wide robots.txt. No changes were made to host-level crawler rules. Indexing and ranking are not guaranteed. The static pages contain catalogue metadata, not copies of original datasets; non-data entries are labelled as such. Homepage analytics is unchanged; static page analytics is not enabled.

## Research collections

The same generator creates `docs/research/` from catalogue task tags, knee-quality evidence and research-use literature associations. Regenerate after edits to any of these three inputs and commit the output. Collection counts overlap; labels and suitability are provisional. The thermal collection separates temperature-bearing candidates from related resources; QML inclusion requires an explicit recorded quantum method. The CI check rejects stale generated outputs.
