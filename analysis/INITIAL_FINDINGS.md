# Initial findings — TX-42AS650E firmware 3.114

Inspection date: 2026-12-04  
Working source: owner-supplied archives, copied to an isolated local analysis directory. Original archive bytes were not modified.

## 1. Archive inventory

### Original update archive: `P145_3114.zip`

- ZIP integrity test: passed.
- ZIP entries: 1.
- Entry: `SDDL.SEC`.
- Entry size: 94,533,232 bytes.
- SHA-256 of ZIP: `d4f9da728b05287335a7dfb2ff78baa36d2c5aa674d975fc6573e921ff785157`.
- SHA-256 of extracted `SDDL.SEC`: `bb119fa0b83e58d3fcbfa70026ae9911ef1afcf8291b709a6b044fd71e06ee46`.

### Extracted output archive: `vystup(1).zip`

- ZIP integrity test: passed.
- Entries: 21.
- SHA-256: `c855cf8669241f6093234bd89ccb92f2dff4469698fa4aea217233a31656d7a9`.
- Contains `BOOT.bin`, `SDIT.FDI`, `PEAKS/DLDATA_LIST.TXT`, and `PEAKS/root.tgz`, plus numbered text files `000.TXT` through `014.TXT`.
- `root.tgz` expands as a gzip-compressed tar archive with 14,260 members.

## 2. Confirmed model and firmware identifiers

- `root.tgz:./usr/target/version.txt` contains exactly `3.114`.
- `root.tgz:./lsidata/output/e42as650e.dat` exists (4,507 bytes) and contains the model identifier `E42AS650E` and panel-data labels `Ver1.12`.
- This independently corroborates the owner's stated model and firmware baseline.

Important: `Ver1.12` inside the panel-data file is not the system firmware version; the system version is the separate `usr/target/version.txt` value `3.114`.

## 3. HEVC investigation — preliminary, not a capability confirmation

The executable `./usr/local/bin/shipment` (ELF, 191,724 bytes) contains embedded strings including:

- `UBhevc-dec`
- `H83HEVC`
- `HEVC-DEC ROM`
- `HEVC-DEC SOFT`

These strings are real observations in this firmware image. However, `shipment` is a generic service/factory executable and the strings alone do **not** establish that the TX-42AS650E's hardware has an HEVC decoder, that the HEVC component is installed/active for this model, or that the DVB-T2 tuner path can decode HEVC broadcasts.

The next investigation must trace where these identifiers are used, determine whether matching decoder payloads exist, and identify the actual SoC/tuner hardware. A model-specific service manual or official codec specification is still needed.

## 4. Update structure observations

- The extracted output has a `PEAKS/root.tgz` root filesystem and a separate `BOOT.bin`.
- `PEAKS/DLDATA_LIST.TXT` contains `-*/dev/emmc9|root`.
- `SDIT.FDI` is a 1,388-byte binary manifest beginning with bytes `11 22 33 44` and contains the labels `PEAKS` and `BOOT`.
- The original package is a single `SDDL.SEC` payload. Its exact encryption/signature/update-validation properties have not yet been established.

Do not infer that the extracted files can be repackaged into an accepted update. No repacking or installation has been attempted.

## 5. Immediate next steps

1. Trace the HEVC-related strings and references in `shipment` and the rest of the root filesystem.
2. Inventory all HEVC-named files and candidate decoder libraries/firmware payloads.
3. Inspect model-specific config and middleware references without executing firmware binaries.
4. Identify SoC and tuner/demodulator from reliable documentation.
5. Keep the 3.115 target as a research label only until a genuine version delta or a safe, testable feature change is identified.
