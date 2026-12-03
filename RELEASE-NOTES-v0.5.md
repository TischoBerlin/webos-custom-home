# v0.5 — Documentation and patch preview

Draft for maintainer review; not a published release.

## Included
- Expanded device-specific Home integration and firmware mitigation documentation.
- Original project credits, reference manifests and lifecycle scripts.
- Recovered JavaScript patch and checksum-gated local patch helper.
- Proposed local packaging workflow and verification report.

## Limitations
- No prebuilt IPK is distributed. Third-party rights and bundled dependency notices require further review before binary publication.
- Exact upstream release provenance, full package build, and fresh installation remain unverified.
- Hardware observations apply to the LG 55NANO919PA with firmware 03.53.45 only. Reference script changes are not independently hardware-tested.
- Firmware mitigation is not a guarantee against updates; rollback has not been tested end-to-end.

Review the [README](README.md), [installation options](INSTALLATION-OPTIONS.md), [credits](CREDITS.md) and [verification report](TEST-RESULTS.md) before use. Maintainer approval is required before merging or tagging.

## Outstanding review limitations

Original application: https://github.com/partridgeworks/webos-launcher . No modified IPK is supplied. No literal embedded PNG payload was found in the JavaScript; the data URI is constructed at runtime. The upstream third-party notice has been located; exact release correspondence remains unverified, and full SDK packaging has not been tested. This is a documentation and patch review draft, not a fully validated release.
