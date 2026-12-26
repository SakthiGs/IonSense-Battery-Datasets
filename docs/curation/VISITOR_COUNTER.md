# Visitor counter

The dashboard can show how many people read the catalogue. The number comes from the
Google Analytics property IonSense already runs — not from a third-party counter service,
which would hand another company a record of who reads the site and would show a figure
nobody can check.

Until the two secrets below exist, the daily job is a no-op, `docs/visitors.json` holds
nulls, and the dashboard shows no counter at all. A counter that invents a number is worse
than no counter.

## Turning it on

1. In Google Cloud, create a service account and download its JSON key. It needs no roles
   in the Cloud project.
2. In GA4: **Admin → Property access management → +** and add the service account's email
   with the **Viewer** role on the IonSense property.
3. Find the numeric property id: **Admin → Property details**, top right. It looks like
   `123456789` and is not the `G-` measurement id.
4. In GitHub: **Settings → Secrets and variables → Actions → New repository secret**, twice:
   - `GA4_PROPERTY_ID` — the numeric id from step 3.
   - `GA4_SERVICE_ACCOUNT` — the whole contents of the JSON key file.
5. Run **Actions → Update visitor count → Run workflow** to fill it immediately. After that
   it runs daily.

## What is published

`docs/visitors.json` holds two aggregate numbers and the window they cover: active users
and page views over the last 28 days. Nothing identifying any visitor is requested from
Google, stored in the repository, or shown on the page.

The footer then reads, for example: **214** researchers visited in the last 28 days,
reading 863 pages · counted 2026-12-26.

## Turning it off

Delete either secret. The job keeps running and keeps doing nothing, and the counter
disappears once `visitors.json` is reset to nulls.
