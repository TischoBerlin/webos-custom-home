# Installation options — draft

**Neither new packaging route has been tested on a TV.** Do not enable native Home integration until the launcher and manual WAM launch work.

## A. Neutral edition
A locally prepared candidate replaces 22 app and 30 input PNGs with neutral graphics, preserving paths and dimensions. JavaScript and manifests are unchanged. Binary publication is withheld pending third-party license review. SHA-256 of candidate: `a5fb06acdf3dc88df83a73de775bb3e3a9f740dcaf5dcc7a8d874694d33e0d7f`.

## B. Local build
Obtain the original IPK from [upstream releases](https://github.com/partridgeworks/webos-launcher/releases). Install and test using [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop). To build a separate local copy, unpack the original IPK (ar archive containing data.tar.gz), copy its application directory, apply the supplied manifest and the matching JavaScript patch once available, retain all assets and licenses, and package the application directory with the webOS CLI `ares-package`. Install the resulting IPK using Dev Manager. The exact upstream build and patch are still being verified; this is a proposed workflow, not a reproducible build yet. Do not redistribute third-party assets without permission.

See README for manual WAM validation, boot hooks and recovery.

