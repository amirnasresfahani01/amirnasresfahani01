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

## Three-engine verification — 8 December 2026 UTC

The expanded Playwright matrix passed all 24 scenarios on Ubuntu 24.04 at revision `b77072cc69df580ab785e42d755b6df51949c48b`.

| Engine | Version | Scenarios passed | Minimum light contrast | Minimum dark contrast | Evidence archive |
| --- | --- | ---: | ---: | ---: | --- |
| Chromium | 134.0.6998.35 | 8/8 | 5.835:1 | 8.572:1 | [Screenshots and JSON](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47965322296/artifacts/16125393310) |
| Firefox | 135.0 | 8/8 | 5.835:1 | 8.572:1 | [Screenshots and JSON](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47965322296/artifacts/16124024195) |
| WebKit | 18.4 | 8/8 | 5.835:1 | 8.572:1 | [Screenshots and JSON](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47965322296/artifacts/16124189706) |

Across the matrix: 120 successful image decodes, 1,824 text contrast comparisons (76 elements per scenario), 24 successful skip-link activations, no document-level horizontal overflow and no captured page errors. Contrast uses computed text color and nearest opaque background; the threshold is 4.5:1. The checks do not cover text embedded in images, complex compositing or all accessibility requirements.

[Recorded successful three-engine CI run](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/runs/47965322296). Archives expire after 30 days. The initial matrix run failed because the output parent directory was missing; the directory creation was corrected before the successful recorded run. WebKit on Linux is not physical-device Safari verification.
