# Static portfolio

Open index.html locally to preview the site (images load from public GitHub repositories). The site uses semantic HTML and responsive CSS; no JavaScript, site-owned analytics or build dependencies.

## Reports

Five report pages show the results as SVG and HTML charts, with data tables, light and dark themes and a mobile layout. `scripts/build_reports.py` generates them from `scripts/report_data.json`; edit those files, not the pages. `scripts/export_model_data.py` recreates the model data and stops if the metrics differ from the published evaluations. The PDF is a printable copy of the five pages. The labs require a separate Python environment.

## Local verification

From the repository root, run `python -m http.server 8000 --bind 127.0.0.1 --directory docs` and open http://127.0.0.1:8000/ in a browser. Stop the server with Ctrl+C.

Run `python -B -m unittest discover -s tests -v` with Python 3.12. The offline checks cover structure, internal anchors and files, approved external link hosts, project evidence links, alternative text and selected public-content restrictions. They do not verify external HTTP availability, full HTML conformance or Git history.

The [browser verification report](../BROWSER.md) records 24 passing viewport/theme scenarios across three Playwright engines, including 1,824 text contrast comparisons. The [browser workflow](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/workflows/browser-rendering.yml) can regenerate screenshot and JSON artifacts. These checks are not complete accessibility certification or manual visual review.

## Publish with GitHub Pages

The account owner can open [Pages settings](https://github.com/amirnasresfahani01/amirnasresfahani01/settings/pages), select Deploy from a branch, main, /docs, then Save. This repository does not enable Pages automatically.

Before sharing a deployed URL:

- Confirm deployment success and the actual URL in Settings.
- Open the actual HTTPS URL in a private browser window; verify the five project images, four evidence-library links, stylesheet and favicon.
- Check keyboard navigation, narrow-screen rendering and light/dark mode on the deployed site.
- Review the published content and external requests; the static source contains no analytics scripts, cookie-setting code or forms, but hosting services have their own policies.
- Only advertise the live URL after these checks pass.

All displayed results link to the original public reports. The site source is versioned independently from the account profile README. The HTML declares a restrictive Content Security Policy; GitHub-hosted images remain external dependencies.

## Rollback

If a deployment introduces an issue, restore the previous verified source through a reviewed revert pull request. Confirm the next deployment completes. Do not delete the repository or alter unrelated account settings.
