# Roadmap: research target 3.115

## Phase 0 — preserve inputs
- [ ] Obtain both source archives in the active analysis workspace.
- [ ] Record SHA-256 hashes and sizes.
- [ ] Preserve immutable copies.

**Exit criterion:** reproducible inventory of the original 3.114 package and extracted output.

## Phase 1 — understand the platform
- [ ] Identify board, SoC, tuner and demodulator.
- [ ] Confirm hardware codec capabilities from primary documentation.
- [ ] Separate DVB-T2 reception support from USB/media playback support.

**Exit criterion:** evidence-based answer whether DVB-T2 HEVC is possible on this hardware.

## Phase 2 — understand firmware 3.114
- [ ] Map package/container structure.
- [ ] Identify root filesystem and application/middleware components.
- [ ] Record model/version checks and update integrity mechanisms without attempting to bypass them.
- [ ] Build a component inventory.

**Exit criterion:** documented architecture and a repeatable, read-only analysis process.

## Phase 3 — compare stock versions
- [ ] Locate official later/alternate firmware packages, if any.
- [ ] Compare metadata and components.
- [ ] Identify whether a 3.115 version number corresponds to any genuine Panasonic release or is purely a research label.

**Exit criterion:** a change list supported by evidence.

## Phase 4 — feasibility decision
- [ ] Decide whether the requested feature is hardware-feasible.
- [ ] Identify the smallest safe software-level experiment, if any.
- [ ] Define validation and recovery requirements.

**Exit criterion:** written go/no-go decision. No TV flashing during research phases.

## Phase 5 — experimental build (only if justified)
- [ ] Keep changes isolated and reproducible.
- [ ] Verify all payloads and metadata.
- [ ] Do not claim installability without documented acceptance and recovery evidence.

**Current status:** Phase 0 blocked until the archives are available to the active analysis workspace.
