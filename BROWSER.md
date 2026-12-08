# Browser verification

[Back to overview](README.md) · [Engineering activity](ACTIVITY.md)

The static portfolio was served locally in GitHub Actions and exercised using Chromium 134.0.6998.35 on Ubuntu 24.04 on 8 December 2026 UTC.

| Viewport | Light | Dark | Images decoded per scenario |
| --- | --- | --- | ---: |
| 320 × 800 | Pass | Pass | 5 |
| 390 × 844 | Pass | Pass | 5 |
| 768 × 1024 | Pass | Pass | 5 |
| 1440 × 1000 | Pass | Pass | 5 |

All eight scenarios passed the defined assertions: five project articles, four evidence cards, one main heading, successful image decoding, no document-level horizontal overflow, keyboard activation of the skip link and no captured page errors.

- [Recorded CI run](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47958681385)
- [Eight screenshots and JSON results](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47958681385/artifacts/16123165294) (expires after 30 days; sign-in may be required)
- [Current browser workflow](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/workflows/browser-rendering.yml)
- Tested revision: `71dac1fba007c00cfcf9eede2909ff98fa915f67`.

These checks are not a comprehensive accessibility audit, human visual review, multi-browser certification or verification of a deployed GitHub Pages site. Screenshots are captured evidence, not manually reviewed design approvals.
