# HarnessLoop

A bilingual, static business website. Chinese lives at `/zh/` (home) with root-level subpages; English lives under `/en/`. In production the apex path `/` redirects to `/en/`; language switches use stable URLs, never browser sniffing. The canonical production origin is **https://harnessloop.ai**. All demonstrations are synthetic, not customer results or live AI runs.

## Build and test

Requires Node.js and Python 3. No npm runtime packages or environment secrets are required.

```sh
npm run build             # local default: noindex preview
npm test                  # routes, demo, motion, release policy, SEO and source registry
npm run build:production  # explicit local production build
```

`build.py` renders the shared template; `en_content.py` holds English copy. Pages are assembled in this order: `refine.py` (structure), `seo.py` (FAQ, metadata, structured data), `solutions.py` and `demo.py` (the examples and the interactive brief demo), `business.py` (home and contact bodies) with `landing.py` (interactive homepage preview), `release.py` (privacy text, contact brief, indexing policy). Each language has 15 canonical pages including the freight assistant, two operations guides and three free freight tools. The freight offer lives in `freight_page.py` and the guide copy, heading anchors and references in `freight_guides.py`. CSS and browser JavaScript sources live in `dist/assets`; do not delete that directory before building. Serve `dist` with any static HTTP server, not `file://`.

### Indexing boundaries

- When `VERCEL_ENV` exists, it is authoritative. Only `VERCEL_ENV=production` enables indexing.
- Vercel Preview and Development builds stay `noindex,nofollow` with `robots.txt: Disallow: /`, even if `SITE_ENV=production` is set.
- Outside Vercel, default is private-preview indexing policy. `SITE_ENV=production` is an explicit local override.
- Committed `dist` is the preview build. Vercel must execute the configured build command; do not skip it and serve committed HTML directly.
- Production has canonical URLs, reciprocal Chinese/English hreflang, sitemap, Open Graph and Twitter summary metadata. A sitemap does not guarantee indexing.
- The root and `/index.html` redirect permanently to `/en/`. Nested `index.html` URLs redirect to the corresponding directory. When significantly updating both translations of a page, set its actual revision date in `build.py` (`modified`). Omit dates for unknown revisions and avoid stamping every build.

### Figures and sources

`sources.py` is the only registry for regulatory figures and official links used on the site (ISF timing and penalty, FMC detention and demurrage billing, 19 U.S.C. § 1592, China customs late-declaration fee). Each entry records the issuing body, URL, figure, last verification date and the next quarterly review.

- A page may quote a figure only with its source link next to it.
- `source-tests.py` fails when a body contains an unregistered external link, a retired figure or a promotional pattern such as "guarantee compliance" or "up to N%".
- The test prints the next review date. When it is due, re-open each official page, update `checked`, and update or remove the figure if the text has changed. Some official sites block automated fetches; that re-check is a manual task.

## Deploy to Vercel

Import the repository with:

- Framework preset: **Other**
- Root directory: **repository root (`./`)**, not `harnessloop-web`
- Build command: **`npm run build`** (also declared in `vercel.json`)
- Output directory: **`dist`** (also declared in `vercel.json`)
- No application secrets or API credentials.

Vercel's build environment must provide Python 3. Verify the actual build log and fail rather than deploying stale generated files if the command fails. `vercel.json` provides a 308-style permanent host redirect from `www.harnessloop.ai` to the apex domain and conservative security headers. Configure both domains in Vercel and use the DNS targets shown by that specific project. Preserve mail MX and TXT records. No DNS change or deployment is performed by this repository.

## Privacy and interaction

- The brief tool is a non-submitting control group, not an HTML form. With JavaScript disabled, its input cannot become a native GET submission or URL query.
- JavaScript validates inputs and generates plain text locally; copy and mailto are user actions. Mailto opens a draft, never automatically sends it.
- CSP blocks native form submissions and restricts script loading and fetch requests to this origin. The referrer policy limits the Referer header to the origin.
- [Vercel Web Analytics](https://vercel.com/docs/analytics/quickstart) counts visits on the production origin only. The template loads `dist/assets/analytics.js` before `/_vercel/insights/script.js`. Only predefined campaign codes can be attached to reported canonical landing URLs. The public canonical itself is unchanged. Fragments, other query values, form fields, draft contents and review decisions are excluded. No tracking cookies or visitor IDs are configured.
- To verify an enabled Vercel project after deployment, visit `https://harnessloop.ai/en/` in a regular browser. Check for a successful POST to `/_vercel/insights/view` and a page view in the project's Web Analytics dashboard. Previews and locally served production builds should issue no analytics requests.
- Language is chosen through stable URLs and the header link. In-site links keep the chosen language without cookies or local storage.

### Campaign links and actions

Use one of these public links or a combination of the codes below. Do not include customer names, emails, shipment identifiers or free text in URLs.

- `https://harnessloop.ai/en/freight-email-automation/?utm_source=linkedin&utm_medium=social&utm_campaign=freight_email`
- `https://harnessloop.ai/freight-email-automation/?utm_source=wechat&utm_medium=community&utm_campaign=freight_email`

| Parameter | Accepted codes |
| --- | --- |
| utm_source (required) | linkedin, reddit, wechat, partner, newsletter |
| utm_medium | social, community, referral, email |
| utm_campaign | freight_email, freight_exceptions, freight_brief, freight_demo, lfd_checker, freight_triage, morning_brief |

The current tab may cache approved codes and an expiry time in session storage. Internal navigation carries these codes to action events for up to 30 minutes. A new tagged visit replaces the codes. An untagged external entry clears them. If storage is disabled, only events on the tagged page have those codes.

In Web Analytics, review [custom events](https://vercel.com/docs/analytics/custom-events) by language and campaign. `demo_complete` counts the first completed review per page load. `sample_click`, `assessment_click` and `email_click` count clicks on the sample brief, assessment link or contact email respectively. Count actual inquiries separately from email clicks, using received inbox messages or (if intake is enabled) the confirmed receipt event inquiry_received. ChatGPT links with utm_source=chatgpt.com or chatgpt, or exact HTTPS chatgpt.com, www.chatgpt.com or chat.openai.com referring hosts, are normalized to utm_source=chatgpt for a maximum 30-minute same-tab attribution window. No referrer paths, conversation identifiers, receipt IDs or form content are added. Attribution is observed, not complete: stripped referrers are unknown; these codes are not evidence of ChatGPT rankings.

### Freight exception morning brief

The end-to-end workspace lives at `/freight-morning-brief/` and `/en/freight-morning-brief/`. Build the shell and header-only templates with `morning_brief.py`. To update the two share cards run `node tools/render-media.cjs freight-morning-brief` in the media environment below.

- `dist/assets/brief-mail.mjs` takes pasted messages via the worksheet or reads UTF-8 TXT and plain-text MIME parts in EML files. Use up to 20 messages, 60,000 extracted characters, 2 MiB per file and 6 MiB total. No attachments or HTML rendering.
- `dist/assets/brief-files.mjs` reads CSV, tab-separated text and the first worksheet of a standard XLSX file. The file limit is 5 MiB, with a 100,000-character ledger limit and at most 500 data rows. Flatten formulas to values before import. Password-protected workbooks, old XLS files and macros are unsupported. Native spreadsheet import needs DOMParser and DecompressionStream for compressed worksheets. Paste values if unavailable. Exports use XLSX text cells, frozen headers and a filter.
- `dist/assets/brief-rules.mjs` uses the shared triage and LFD rule modules. A clearly labeled ISO date in a single-row match may supply an unverified notice. No release or booking follows from email text. Conflicts, missing IDs and ambiguous messages stay visible until manually checked. A skipped ledger line has its own follow-up. Changing a deadline clears the source, and changing pickup clears its appointment. Copied reports and exports include IDs, owners and notes. Raw message text stays out of both.
- The two standalone tools can open a new on-site brief tab. Hand-off is opt-in via a single same-origin postMessage exchange between the opening and opened tabs, with no customer payload in URLs or web storage. Refreshing or leaving the page discards the worksheet. Never test with customer data.
- `brief_generate`, `brief_combined` (mail and shipment records), `brief_link` (manual linking), `brief_copy` and `brief_excel` (download click) are counted once per production page load outside examples. Events carry only language and preapproved attribution codes. They do not measure the correctness of a match, delivery of a file or a sale.

### Freight email triage

The free worksheets at `/freight-email-triage/` and `/en/freight-email-triage/` accept up to 20 redacted messages separated by a line containing `---`. A CSV or tab-separated ledger of up to 500 rows is optional. MBL and HBL can occupy separate named columns. Empty-ID rows are flagged. Multiple named containers can be grouped if they unambiguously belong to the same shipment. Use booking, B/L, container and optionally job ID in that order, or label the columns. Preserve leading zeros. See `freight_triage.py` for examples and `dist/assets/triage-rules.mjs` for keyword detection and exact ID matching. Run `node triage-tests.mjs` after building and `node tools/render-media.cjs freight-email-triage` to regenerate share cards.

The page uses local rules. It does not read mailboxes, persist messages or write matches back. Verify candidates against the original message and source records. CSV output contains identifiers and matched keywords, excluding the original subject and body. The first successful run and first copy or CSV download outside sample mode emit `triage_run` and `triage_export` once each per page load. No input or result values are sent. A run does not establish a correct match.

### Last Free Day checker

The free English and Chinese tools live at `/en/last-free-day-checker/` and `/last-free-day-checker/`. Edit `lfd_checker.py` for page content, `dist/assets/lfd-rules.mjs` for date and status logic, and `dist/assets/lfd-checker.js` for the local worksheet. Run `node lfd-tests.mjs` after building. To refresh only its share cards run `node tools/render-media.cjs last-free-day-checker` in the media environment described below.

The review uses terminal-local calendar dates, with the device date as an editable starting value. Verify the source explicitly. Changing either LFD clears that selection. There is no portal connection, fee calculation or automated dispatch. Example and personal records stay separate in page memory. The first successful clipboard copy from a non-example check fires `lfd_copy` once per page load, without input values or text. Manual copies, downloads and example copies are excluded. No copy event establishes a pickup, inquiry or confirmed delivery.

### Media and examples

The freight email guide includes a three-message matching exercise. Its records, suggested answers, two-container comparison and CSV exports live in `freight_practice.py`. Both guides link to the same morning brief template in each language. Run `npm run build` to refresh the UTF-8 CSV files with an Excel-compatible byte order mark. Keep sample records fictional. With JavaScript disabled all three messages and their answer disclosures remain available.

Web Analytics counts `exercise_complete` on the third decision once per page load and `template_click` on a CSV link click. Neither event includes choices, scores or document contents. A click alone cannot confirm a completed download.
- The localized 54-second walkthroughs are [GitHub release assets](https://github.com/helenalhq/media/releases/tag/harnessloop-v2.0) named `freight-brief-{en,zh}.mp4`. Keep this release public. The site serves the posters and requests the selected video from GitHub on play. Native controls work without JavaScript. On failure, the player offers the interactive demo in the same language. For the next release, upload both files to `helenalhq/media`, then update `VIDEO_TAG` in `sources.py`, the link here and the expected tag in `tests.mjs`.
- The freight solution walkthrough uses public-facing, synthetic labels and examples inspired by the plugin. It makes no network calls, renders all five steps without JavaScript and respects reduced motion. It shows an agreed-channel morning brief, not a live customer deployment or guaranteed integration.
- Motion has pause, manual steps, reduced-motion support and visibility suspension. Cards fade in once on scroll (`motion.js`), only when the visitor has not asked for reduced motion; everything is visible without JavaScript and in print. The mobile menu closes with Escape or an outside click.
- Typography is self-hosted: Instrument Sans and Instrument Serif (SIL Open Font License, see `dist/assets/fonts/`).
- A static explanatory fallback is supplied when JavaScript is unavailable.

## Search and downloadable assets

The visible questions and JSON-LD use the same topics in `seo.py`. Keep the topic keys stable to preserve links across locales. Changing the package price starts in `freight_page.py`. Update the visible scope wherever the package is mentioned. Run `npm test` to check reciprocal language links, in-page destinations, title and description parity, external sources and examples.

The site serves prebuilt images and two sample PDFs. When editing page titles in `release.py` or the sample in `tools/render-media.cjs`, regenerate them with `node tools/render-media.cjs` from a developer environment with Playwright, Chrome and PingFang SC or Noto Sans CJK SC available. Inspect both A4 samples and the 1200 × 630 share images under `dist/assets/share`. Rendering needs no external service and adds no dependencies to deployment.

The homepage and How it works pages share the diagram in `architecture.py` and `dist/assets/architecture.css`. After changing the diagram, run `node tools/render-architecture.cjs` in the same environment to export both 2880 × 1620 handouts to `dist/assets/harnessloop-architecture-{zh,en}.png`. The pages load the smaller `workstation.webp` and display the labels as HTML. Users can download the PNGs separately.

## Release verification (2026-11-26)

Automated checks: 18 locale routes, local links/assets, bilingual content, safe plain-text brief generation, email parameter encoding, language choices, five-stage state machine, reduced motion, no native form fallback, four environment-policy combinations, canonical/hreflang/share metadata with titles that match across tab, social preview and structured data, 18 sitemap entries (16 in preview), 404, and the source registry above. The demo's headline counts (6 items, 3 anomalies, 1 draft) are checked against its rows. Visitors can edit, approve, decline or reset the synthetic reply in the current browser page.

Not proven by local tests: Vercel's actual HTTP routing/build environment, production TLS, DNS propagation, final mobile rendering, browser console, screen-reader behavior, mail application behavior or receipt at `contact@harnessloop.ai`. Verify these against the deployed preview/production artifact before announcing the launch.

The privacy text describes the implemented website and user-initiated email flow. It does not invent a legal entity, a retention period or compliance certification. The operator must confirm any legally required identity/contact disclosures and actual business data-handling obligations before launch. Email MX records alone do not prove the specific mailbox exists or receives mail.

## SEO/GEO update (2026-11-15)
Stable language URLs, bilingual visible FAQ with matching JSON-LD, Organization/WebSite/WebPage entities and a local social preview image. No automatic locale redirection. No claims of guaranteed search ranking, AI citations or FAQ rich results.

## Review (2026-11-26)

Page titles name the page's subject rather than only its nav label. The demo states its counts consistently and no longer suggests that static rows expand. On narrow screens the audit table stacks into cards and the statistics row keeps three columns. Legacy home-page code was removed. Not done yet: a real lead-capture form (the brief is still generated locally and sent by the visitor) and A/B tests on the calls to action.

## Website inquiry setup

The submission form is off on production unless the site is built with `LEAD_INTAKE_ENABLED=1`. A default Preview shows the disabled design. The existing direct email and local email draft remain accessible. No automated outbound email is configured; the restricted database is the source of truth until an owner assigns inbox notifications and validates them.

1. Use dedicated, separately scoped HarnessLoop Supabase projects for Preview and Production, never another product database. Apply `supabase/intake.sql` separately, then as the database owner insert one row into `harnessloop_intake.config(environment)` using exactly `preview` or `production` for that project. Do not change the marker to reuse a project across environments.
2. In each corresponding Vercel environment configure `LEAD_DB_URL` (project API origin, no path), `LEAD_DB_SECRET` (server-only Supabase secret key), and a separate random `LEAD_HMAC_SECRET` of at least 32 characters. Vercel system environment variables must be exposed for `VERCEL_ENV`, `VERCEL_URL`, and `VERCEL_BRANCH_URL`. Never put keys in HTML, repository or chat.
3. Set `LEAD_INTAKE_ENABLED=1` only for the environment whose database is configured. Redeploy, submit one fictional lead, confirm the exact receipt UUID exists in `harnessloop_intake.leads`, test a retry and verify email fallback. Do not claim receipt on any failed or unconfirmed write. Unset the feature flag and redeploy to fall back to email without deleting received leads.
4. The project owner reads inquiries through private Supabase dashboard access. Use the `reviewed_at` column to record triage; do not share the table with visitors. Agree who checks inquiries and how long to retain them before production. Delete synthetic rows after acceptance and keep content/addresses out of public analytics.

The function has no read or list endpoint. Only the backend can invoke storage. A per-network hashed hourly bucket and an idempotency UUID help curb accidental duplicate requests; no raw IP is stored by the intake code. Runtime failures leave the client form available for retry or direct email.
