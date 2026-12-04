# FW_Panasonic

Research project for the Panasonic TX-42AS650E television.

**Target:** investigate a safe, technically justified path from the stock firmware **3.114** toward a research build labelled **3.115**.

> This repository is a firmware-analysis workspace, not a flashable firmware release. Nothing here should be installed on a television.

## Current baseline

- TV model: Panasonic TX-42AS650E
- Reported installed firmware: 3.114
- Original update package supplied in the conversation: `P145_3114.zip`
- Extracted output archive supplied in the conversation: `vystup(1).zip`
- Intended research target: 3.115

The two archives are not currently present in this repository. Before drawing conclusions from their contents, add the original files to a private local working directory or an access-controlled release/artifact store. Do not commit proprietary firmware blobs to this public repository.

## Work plan

1. Preserve and identify the original 3.114 package (hashes, file inventory, metadata).
2. Inspect the extracted update structure and determine which files are containers, payloads, metadata, or signatures.
3. Identify the TV platform, SoC, tuner/demodulator, and video-decoder capabilities from verifiable evidence.
4. Establish whether DVB-T2 HEVC is supported by the hardware or could only be enabled by software.
5. Compare available stock firmware versions and document exact differences.
6. Only then assess whether a 3.115 research build is technically feasible.

## Safety rules

- Never flash an experimental image to the TV.
- Never overwrite the only copy of the original update package.
- Do not assume that successfully extracting an update means it can be rebuilt or accepted by the TV.
- Do not modify bootloader, signature, encryption, or secure-update mechanisms as a shortcut.
- Any future test image must have a documented provenance, integrity checks, compatibility evidence, and a recovery plan before installation is even considered.

## Repository layout

- `docs/DEVICE_PROFILE.md` — known device facts and open hardware questions
- `docs/UPDATE_FORMAT.md` — update-package analysis and verification notes
- `docs/ROADMAP.md` — staged work plan and acceptance criteria
- `analysis/BASELINE.md` — current baseline and evidence ledger
- `tools/README.md` — analysis tooling

## Evidence labels

- **Confirmed** — directly observed in supplied files or reliable primary documentation.
- **Reported** — supplied by the owner but not independently verified.
- **Hypothesis** — plausible interpretation that still needs evidence.
- **Unknown** — not established yet.
