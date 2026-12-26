"""Read visitor numbers from the site's own Google Analytics property.

The dashboard shows a visitor count. It comes from the property IonSense already
runs, not from a third-party counter service: no other company is handed a record
of who reads the catalogue, and the figure can be checked against the GA4 console.

Only two aggregate numbers leave Google: active users and page views over a fixed
window. Nothing identifying anyone is requested, stored or published.

Needs two repository secrets:
  GA4_PROPERTY_ID        the numeric property id, for example 123456789
  GA4_SERVICE_ACCOUNT    the JSON key of a service account granted Viewer on that
                         property in GA4 Admin -> Property access management

Without them the script writes nothing and exits 0, so the workflow is harmless
until the secrets exist and the dashboard simply shows no counter.

Run: python scripts/fetch_ga_visitors.py
"""

import json
import os
import sys
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "visitors.json"
WINDOW_DAYS = 28


def main():
    property_id = os.environ.get("GA4_PROPERTY_ID", "").strip()
    creds_json = os.environ.get("GA4_SERVICE_ACCOUNT", "").strip()
    if not property_id or not creds_json:
        print("GA4_PROPERTY_ID or GA4_SERVICE_ACCOUNT is not set; leaving the counter alone.")
        return 0

    try:
        from google.analytics.data_v1beta import BetaAnalyticsDataClient
        from google.analytics.data_v1beta.types import DateRange, Metric, RunReportRequest
        from google.oauth2 import service_account
    except ImportError:
        print("google-analytics-data is not installed; run "
              "pip install google-analytics-data", file=sys.stderr)
        return 1

    credentials = service_account.Credentials.from_service_account_info(json.loads(creds_json))
    client = BetaAnalyticsDataClient(credentials=credentials)
    start = date.today() - timedelta(days=WINDOW_DAYS)
    report = client.run_report(RunReportRequest(
        property=f"properties/{property_id}",
        date_ranges=[DateRange(start_date=start.isoformat(), end_date="today")],
        metrics=[Metric(name="activeUsers"), Metric(name="screenPageViews")],
    ))
    if not report.rows:
        print("The property returned no rows; leaving the counter alone.")
        return 0
    values = [int(v.value) for v in report.rows[0].metric_values]

    payload = {
        "updated": date.today().isoformat(),
        "window_days": WINDOW_DAYS,
        "since": start.isoformat(),
        "visitors": values[0],
        "views": values[1],
        "note": ("Active users and page views over the last %d days, read from the IonSense "
                 "Google Analytics property. Aggregate counts only." % WINDOW_DAYS),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"{payload['visitors']} visitors and {payload['views']} views since {payload['since']}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
