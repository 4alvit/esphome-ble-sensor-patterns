# Changelog

## [0.1.7] - Unreleased

### Changed

- chore(deps): refresh pip-compile outputs application dependencies (#182)
- chore(deps): update github actions and reusable workflows (#178)

### Upgrade

TODO(release-owner)

### Security

TODO(release-owner)

## [0.1.6] - 2026-12-20

### Changed

- keep local instruction files out of git.
- add a navigation index for docs/.
- isolate every auto-merge base edit (#94).
- preserve merge identity and withdrawn auto-merge requests (#93).
- use the shared safe scope regeneration guide (#87).
- skip heavy qualification for ordinary documentation (#86).
- Guard dependency updates from source builds (#85).
- Complete dependency update migration to Renovate (#84).
- recheck automatic publication source (#82).
- reconcile lost creation responses (#81).

### Upgrade

Sensor parser behavior and supported profiles are unchanged. Preserve device configuration and the previous accepted source package or firmware for rollback. This source release does not flash devices or certify physical sensor compatibility.

### Security

Limit the single-Daly example's BMS log tag to `WARN`, matching the multi-Daly example, because upstream logs received passwords at `INFO`. Configuration-password redaction and runtime log filtering are separate controls.

The compiler lock now selects upstream-compatible Pillow 13.0.0 and filelock 4.2.6, addressing the dependency constraints tracked in issue #54. All eight pinned ESPHome compile checks, native parser tests, dependency scans and source-bound RC fuzzing remain required. The compiler is a CI-only prerelease; this change does not update or flash existing devices.

## [0.1.4] - Development line

### Changed

- Use the same detected Clang toolchain for native tests and RC fuzz builds, retaining all sanitizer and mutation checks when hosted runner images change.
- Move the Linux validation compiler to the upstream ESPHome 2026.11.0b1 prerelease, synchronizing its policy, eight-job matrix and complete dependency lock.
- Update the JBD and Daly external-component pins to compatible upstream revisions with `format_hex_pretty_to` and sensitive configuration-password handling; keep sensor definitions and control settings unchanged.
- Scope universal compiler-lock regeneration to Linux with dedicated metadata in `.github/pyproject.toml`; preserve x86_64 and aarch64 support without dependency overrides.
- Verify that the policy, CI and compiler lock agree on the selected version. The documented upstream manufacturer-data and Inkbird field-decoding contracts are preserved.
- Refresh the hash-locked firmware build environment: Brotli 1.2.1, brotlicffi 1.2.1.0, certifi 2026.10.19 and setuptools 84.1.0.
- Keep release dependency checks and version allocation evidence aligned with the current shared CI tooling; document retention of the dedicated release-version ledger.

### Upgrade

Sensor parser behavior and supported profiles are unchanged. Preserve device configuration and the previous accepted source package or firmware for rollback. This source release does not flash devices or certify physical sensor compatibility.

### Security

Limit the single-Daly example's BMS log tag to `WARN`, matching the multi-Daly example, because upstream logs received passwords at `INFO`. Configuration-password redaction and runtime log filtering are separate controls.

The compiler lock now selects upstream-compatible Pillow 13.0.0 and filelock 4.2.6, addressing the dependency constraints tracked in issue #54. All eight pinned ESPHome compile checks, native parser tests, dependency scans and source-bound RC fuzzing remain required. The compiler is a CI-only prerelease; this change does not update or flash existing devices.

## [0.1.3] - 2026-10-17

### Changed

- Link the shared illustrated RC fuzzing process and result guides; these documentation links were added after the published v0.1.2 source.

### Upgrade

Parser behavior and supported sensor profiles remain unchanged from 0.1.2. Preserve device configuration and the previous accepted source package or firmware for rollback. Publication does not flash devices.

### Security

No new parser security fix is claimed. Existing compile checks, sanitizer tests and source-bound RC fuzzing remain required; physical sensor acceptance is separate.

## [0.1.2] - Development line

### Changed

- Qualify this release with a bounded RC fuzz campaign, offline target execution, and deterministic seed replay checks.
- Bind release evidence to the exact source and toolkit revision, validate seed corpora, and retain engine execution counts and diagnostic artifacts.
- Document the fuzzing scope, resource limits, and the distinction between synthetic checks and target acceptance.

### Upgrade

Use the existing installation or update procedure. This release changes validation
and release tooling; existing user configuration and data formats are preserved.
Keep the previous immutable release for rollback. Test the exact RC package on the
intended target before accepting a stable promotion.

### Security

Fuzz targets and deterministic preflight commands run offline on synthetic
inputs. Setup and dependency installation may use the runner network. The
campaign rejects missing or invalid seed corpora and incomplete execution
evidence. These checks do not establish untested hardware, integrations,
credentials, or deployment behavior.

## [0.1.1]

### Added

Versioned source archives with explicit membership, extracted-source acceptance,
ASan/UBSan regression tests and RC-only mutation fuzzing of the production Inkbird
parser. Eight pinned ESPHome compile checks remain required.

### Fixed

Replace the unsupported fixed-0x038A/0x2D Inkbird layout with the narrow internal
TH1/TH1 Mini compatibility profile documented from pinned upstream decoders.
Select one configured sensor MAC; reject external-probe frames and unsupported
metadata. Humidity is decoded in hundredths of a percent, not whole percent.


### Security

Reject malformed/truncated input and impossible humidity/battery percentages
before publishing any reading. Sensor selection is not authentication. Source
packages contain only reviewed files, never private credentials or firmware.

Hash-lock Python dependencies and build tools used by firmware CI and YAML
validation. Replace the vulnerable 2025.11.0 compiler dependency set with the
official ESPHome 2026.10.0b1 prerelease and its supported PlatformIO 6.2.0 range.

### Upgrade

Copy `inkbird_th1_parser.h` beside the Inkbird YAML and configure the new private
`inkbird_th1_mac` secret. This example intentionally supports only internal-sensor
frames in the documented profile. Earlier TH2/TH3 claims were not substantiated;
other revisions and external probes require separate validation. No hardware or
radio validation was performed for this source release.

The compile-only CI compiler is a prerelease and now requires Linux with
CPython 3.12. The installer fails before pip on unsupported hosts. The upstream
Intel-macOS dependency branch still contains a vulnerable cryptography pin
and is not supported. Recreate the Linux CPython 3.12 environment
using the documented locks and repeat hardware validation before installing
firmware. No device is flashed by CI. Synthetic CI Noise keys are nonzero because
the new compiler rejects the previously used all-zero fixture; real examples
still require separately generated private per-device keys.

## [0.1.0]

### Fixed

Use ESPHome's built-in Xiaomi HHCCJCY01 and LYWSD03MMC components instead of
unavailable external repositories and unsupported configuration keys. Remove
the speculative Mi Flora frame decoder; it checked for 13 bytes but accessed
byte 14. Pin JBD and Daly external components to explicit source commits.
Correct Daly sensor names and the generic template configuration.

### Security

Require unique per-device Noise API keys in every complete example. Disable
unauthenticated network OTA and HTTP management by default. CI uses public
synthetic credentials only in temporary compile directories and never flashes
hardware. Add required Ruff/Bandit analysis and regression contracts.

### Upgrade

Generate `api_encryption_key` with `openssl rand -base64 32` and keep it in a
private `secrets.yaml`. Set Xiaomi sensor MACs and actual bindkeys there too.
The API client must use the matching key. Use trusted serial updates with the
pinned ESPHome 2025.11.0 compiler; see SECURITY.md for encrypted-OTA requirements
when separately upgrading ESPHome. Removed unsupported Xiaomi battery-voltage,
firmware-version and Daly individual protection entities must not be relied on
by dashboards or automations. Preserve the names of supported measurements.
MQTT remains intended for an isolated trusted LAN unless TLS is configured.
The source release does not certify real-device radio or battery behavior.
