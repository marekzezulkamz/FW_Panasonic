# Hardware profile — TX-42AS650E / LA51

## Identified platform

The TX-42AS650E is listed in Panasonic service documentation as an **LA51 chassis** model. A service manual specifically listing TX-42AS650B/E is indexed as order PCZ1403056CE. The matching LA51 AS650 service schematic for the 55-inch variant provides detailed board-level component identification; exact 42-inch parts should still be checked against the 42-inch manual.

| Part | Identification | Evidence status |
|---|---|---|
| Chassis | LA51 | Confirmed by model-specific service manual listing |
| Main board | TNPH1077 1 A | Secondary repair reference for TX-42AS650 |
| Main SoC | MN2WS0280PB, Panasonic PEAKS-LD6 | Confirmed in LA51 AS650 service-manual parts list for the 55-inch variant; 42-inch variant expected same platform but verify exact BOM |
| DVB demodulator | IC6800, Panasonic part C1AB00004028 | Confirmed in LA51 AS650 service-manual block diagram and parts list |
| Tuner module | TU6705, TDSA-G370D / J3ACAAC00012 | Confirmed in LA51 AS650 service-manual schematic for the 55-inch variant; component reference also lists it for TX-42AS650E |
| eMMC | THGBM5G5A1JBAIR | Secondary repair reference |

Sources:
- Model-specific service manual listing for TX-42AS650B/E, LA51, order PCZ1403056CE: https://www.manualslib.com/manual/2190385/Panasonic-Tx-42as650b.html
- LA51 AS650 service manual, schematic and parts list: https://www.sm.azhand.co/ServiceManuals/AV/TV/TX-55AS650.pdf
- TX-42AS650 component reference: https://tel-spb.ru/remont-tv-lcd/panasonic-tx-42as650

## What the service schematic tells us

The service manual separates the tuner, DVB demodulator and main PEAKS-LD6 IC:
- TDSA-G370D tuner is a separate module.
- IC6800 is explicitly labelled DVB-T2/T/C demodulator.
- IC8000 is listed as MN2WS0280PB / PEAKS-LD6.
- The demodulator connects to the PEAKS processor through a transport-stream interface.

This matters because DVB-T2 demodulation is not the same as HEVC video decoding. The demodulator can recover the transport stream, but the main SoC/video decoder must then decode the video elementary stream.

## HEVC conclusion remains open at silicon level

The model-specific operating instructions specify DVB-T/T2 MPEG2 and MPEG4-AVC (H.264), not HEVC. The firmware contains HEVC-related strings only in the factory/service executable `shipment`, and the extracted root filesystem scan found no filenames containing HEVC/H.265.

We have not found a public primary datasheet for MN2WS0280PB that establishes HEVC capability. Until such evidence is found, the safe assumption is that a firmware-only DVB-T2 HEVC upgrade is not feasible. The official codec specification is a strong negative indicator, but not a direct silicon-die analysis.

## Next tasks

1. Obtain/read the exact 42-inch LA51 service manual and compare its A-board parts list to the 55-inch manual.
2. Search for Panasonic PEAKS-LD6 / MN2WS0280PB technical documentation or codec matrix.
3. Identify the internal silicon behind demodulator IC6800, if possible, from the Panasonic part number C1AB00004028.
4. Continue static analysis of middleware and decoder interfaces; no binary patches yet.
