# Static portfolio

Open index.html locally to preview the site (images load from public GitHub repositories). The site uses semantic HTML and responsive CSS; no JavaScript, tracking or build dependencies.

To publish with GitHub Pages, an account owner can select Settings > Pages > Deploy from a branch, main, /docs, then Save. Check the deployment status and actual URL in Settings before sharing it. This repository does not enable Pages automatically.

All displayed results link to the original public reports. No private information or educational history is included. The site source is versioned independently from the account's profile README.

## Quality checks

Run `python -B -m unittest discover -s tests -v` from the repository root with Python 3.12. The offline checks cover structure, internal anchors and files, approved external link hosts, project evidence links, image alternative text and selected public-content restrictions. They do not verify external HTTP availability, full HTML conformance, browser rendering, WCAG compliance or Git history. Remote images are hosted by GitHub; loading them makes requests to GitHub. No site-owned analytics are included.

The HTML declares a restrictive Content Security Policy for the static page and checks that all five report links are also present in the profile README. These tests are source-level checks, not browser enforcement tests. GitHub-hosted images remain external dependencies.
