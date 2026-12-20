# Usage signals sent to Google Analytics

The dashboard sends seven events beyond the standard page view. They answer the questions a
catalogue owner actually has: what are people looking for, what are we missing, and which
sources do they follow.

| Event | When it fires | Parameters |
| --- | --- | --- |
| `search` | 1.2 s after someone stops typing, for queries of 3+ characters, once per distinct query | `search_term`, `result_count` |
| `search_no_results` | same moment, when the query matched nothing | `search_term` |
| `filter_select` | a facet value is ticked (not when unticked) | `filter_name`, `filter_value` |
| `dataset_open` | a record's detail panel is opened | `dataset_id`, `dataset_category` |
| `outbound_click` | a link to another site is clicked, from a card or a panel | `link_domain`, `link_url`, `dataset_id`, `link_text` |
| `suggest_click` | the suggestion form is opened from a search that found nothing | `search_term`, `result_count` |
| `citation_copy` | a record's BibTeX entry is copied | `dataset_id`, `has_doi` |

`search_no_results` is the most useful of them: every one is a researcher who expected
something the catalogue does not have yet.

## Seeing them in GA4

Events appear in **Reports → Engagement → Events** within about 24 hours, and in
**Reports → Realtime** within seconds.

The parameters need one setup step. GA4 stores custom parameters but will not show them in
reports until each is registered: **Admin → Data display → Custom definitions → Create custom
dimension**, with scope *Event*. Register `search_term`, `filter_name`, `filter_value`,
`dataset_id`, `link_domain` — the quota is 50, so all five fit comfortably. Registration is not
retroactive: data collected before it is not shown, so do it early.

For a question like "what did people search for last week", use **Explore → Free form**,
dimension `search_term`, metric *Event count*, filtered to `search` or `search_no_results`.

## Privacy

No identifiers of our own are set, and nothing is read from the page except the words typed
into the search box, the facet that was ticked, the record opened and the link followed.
Values are truncated to 100 characters.

Nothing is sent when this browser has opted out — the same switch that controls the page
analytics: visit any page with `?ionsense_analytics=off`, which sets
`ionsense_analytics_optout_v1` in that browser's local storage. `?ionsense_analytics=on`
reverses it.
