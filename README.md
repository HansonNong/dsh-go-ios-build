# dsh-go-ios-build

Builds unsigned freesign iOS IPAs for DSH Go **v2.0.0**, matching the Android test package `2.0.0+20000001`.

- Workflow: `iOS unsigned IPA (2.0.0 20000001)` (Actions -> Run workflow).
- Artifact: `ios-unsigned-ipa-20000001` containing `dsh-go-2.0.0-freesign-unsigned-20000001.ipa`.
- The freesign variant empties the five entitlements and removes `PlugIns`, for a free Apple ID with SideInstaller/SideStore/Sideloadly.
- Production parity with Android 20000001: idle-owner recovery + dead-probe retry, recovery-stage 4008 handling, cold-open first-follow window, drawer touch-slop; `gpt_markdown` pinned to 1.4.0.
- No local DSH engine (`app/ios/Engine`, `runtime/out`) is included; this is a remote-host-focused test build, like the Android one.

Patches live in `patches/`; the workflow downloads upstream v2.0.0, checks its pinned SHA-256,
applies patches fail-closed against pinned pre/post git blob ids, checks the resolved
`gpt_markdown` version, and builds with the upstream Flutter 3.47.7 / Xcode 26.6 toolchain.
