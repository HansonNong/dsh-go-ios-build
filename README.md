# dsh-go-ios-build

Builds unsigned iOS IPAs for DSH Go **v1.9.2**, matching the Android test package `1.9.2+19200004`.

- Workflow: `iOS unsigned IPA (1.9.2 19200004)` (Actions -> Run workflow).
- Artifact: `ios-unsigned-ipa-19200004` containing `dsh-go-1.9.2-freesign-unsigned-19200004.ipa`.
- The freesign variant empties the five entitlements and removes PlugIns, for a free Apple ID with SideInstaller/SideStore/Sideloadly.
- Production parity with Android 19200004: idle-owner recovery + dead-probe retry, recovery-stage 4008 handling, cold-open first-follow window, drawer touch-slop; `gpt_markdown` pinned to 1.4.0.

Patches live in `patches/`; the workflow downloads the upstream v1.9.2 tarball, verifies its SHA-256,
applies every patch fail-closed against pinned git blob hashes, and builds with Flutter 3.47.7 / Xcode 26.6.
