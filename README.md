# dsh-go-ios-build

Builds unsigned freesign iOS IPAs for DSH Go **v2.0.0**, matching the Android test package `2.0.0+20000001` reconnect fixes, now **build 20000002** with the upstream launch-crash hotfix.

- Workflow: `iOS unsigned IPA (2.0.0 20000002)` (Actions -> Run workflow, branch `main`).
- Artifact: `ios-unsigned-ipa-20000002` containing `dsh-go-2.0.0-freesign-unsigned-20000002.ipa` and Dart split-debug symbols.
- Build 20000002 fixes the Dart 3.13 AOT LICM null dereference at iOS release startup in `petPendingProvider` (upstream commit `98ae8690`, crash at `focus.host.kind` when `focus == null`). Build 20000001 is broken and must not be used.
- The freesign variant empties the five entitlements and removes `PlugIns`, for a free Apple ID with SideInstaller/SideStore/Sideloadly.
- Production parity: idle-owner recovery + dead-probe retry, recovery-stage 4008 handling, cold-open first-follow window, drawer touch-slop; `gpt_markdown` pinned to 1.4.0.
- No local DSH engine (`app/ios/Engine`, `runtime/out`) or optional Rust CoreDevice/XCTest owner is included; this is a remote-host-focused build.

Patches live in `patches/`; the workflow downloads upstream v2.0.0, checks its pinned SHA-256,
applies patches fail-closed against pinned pre/post git blob ids, checks the resolved
`gpt_markdown` version, builds with Flutter 3.47.7 on `macos-26-intel`, and runs `scripts/verify-ipa.py`.
