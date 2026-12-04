# DVB-T2 HEVC feasibility — evidence update

Date: 2026-12-04

## Strongest evidence found so far

Panasonic's official operating instructions document **TQB0E2402P4** explicitly lists the model TX-42AS650E in its supported model family. In the DVB notice, Panasonic states that the TV was designed (standards as of August 2013) for DVB-T/T2 services using **MPEG2 and MPEG4-AVC (H.264)**. The specifications section repeats the same codec list for DVB-T/T2 reception.

Official Panasonic PDF:
https://tda.panasonic-europe-service.com/docs/2z68149f70z3z3a7ddz656ez706466z23ze35781bec065938786b0b7df3fa4ca68287927f8/tsn3/data/EU/TX39AS650E/OI/920227/TQB0E2402P4.pdf

Relevant locations in the official document:
- Page 3, DVB notice: DVB-T/T2 is specified as MPEG2 and MPEG4-AVC (H.264).
- Page 21, receiving systems: DVB-T/T2 again lists MPEG2 and MPEG4-AVC (H.264).

The document does **not** list HEVC/H.265 for DVB-T2. Panasonic also warns that compatibility with future services is not guaranteed.

## How this relates to the firmware strings

The extracted 3.114 root filesystem contains these literal strings in `./usr/local/bin/shipment`:

- `UBhevc-dec`
- `H83HEVC`
- `HEVC-DEC ROM`
- `HEVC-DEC SOFT`

This proves only that the generic shipment executable contains HEVC-related identifiers. It does not override the model-specific official specification and does not prove that the AS650E has an HEVC-capable tuner/SoC path.

Possible explanations still to distinguish:
1. the executable is shared across multiple TV models, some with HEVC;
2. the identifiers describe optional factory/service components not present or enabled on this model;
3. the hardware has a relevant decoder but the product was not specified or licensed for HEVC reception;
4. the strings are unused or refer to a different subsystem.

## Current technical assessment

**DVB-T2 HEVC support by a firmware-only 3.115 update is currently unlikely and unproven.** The official specification is strong evidence that the shipped design target was DVB-T2 with MPEG2/H.264, not HEVC. It is not yet a definitive proof of the silicon's physical capabilities.

Do not spend effort patching tuner settings or forcing HEVC flags until the SoC and demodulator are identified from reliable hardware documentation. Do not flash an experimental build.

## Next checks

- Inspect the model-specific `e42as650e.dat` and nearby model tables for codec/decoder configuration.
- Trace references to `H83HEVC` and `HEVC-DEC` in the shipment binary and related configuration.
- Identify the main SoC and tuner/demodulator from the LA51 service manual and board documentation.
- Check whether a decoder ROM/firmware payload matching those labels exists in this exact package, and whether it is selected for E42AS650E.
