# dsh-go-ios-build

Builds unsigned iOS IPAs for DSH Go **v1.8.2 + local patches 01-07** on a macOS runner.

- Trigger the `iOS unsigned IPA` workflow (Actions -> Run workflow).
- Artifacts: `dsh-go-1.8.2-ios-unsigned.ipa` and `dsh-go-1.8.2-freesign-unsigned.ipa`.
- The freesign variant empties the five entitlements and removes PlugIns, for a free Apple ID with Sideloadly.

Patches live in `patches/`; the workflow downloads the upstream v1.8.2 tarball, verifies its SHA-256,
applies every patch and builds with Flutter 3.47.7 / Xcode 26.6.
