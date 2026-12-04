# Hardware profile — TX-42AS650E / LA51

## Identified platform

The TX-42AS650E is listed in Panasonic service documentation as an **LA51 chassis** model.

A model-specific service manual listing TX-42AS650B/E is indexed as order PCZ1403056CE. A separate service-manual mirror and a component-reference source identify the main board and tuner as follows:

| Part | Reported identification | Evidence status |
|---|---|---|
| Chassis | LA51 | Supported by Panasonic service manual listing |
| Main board | TNPH1077 1 A | Secondary repair reference; needs confirmation against manual BOM |
| Main SoC | Panasonic MN2WS0280 | Secondary repair reference; needs primary datasheet/manual confirmation |
| Tuner | TDSA-G370D | Secondary repair reference; tuner demodulator/codec capability not yet confirmed |
| eMMC | THGBM5G5A1JBAIR | Secondary repair reference |

Sources:
- Panasonic service manual listing for TX-42AS650B/E, LA51, order PCZ1403056CE: https://www.manualslib.com/manual/2190385/Panasonic-Tx-42as650b.html
- Service manual search result for TX-55AS650E LA51: https://www.sm.azhand.co/ServiceManuals/AV/TV/TX-55AS650.pdf
- Component listing for TX-42AS650: https://tel-spb.ru/remont-tv-lcd/panasonic-tx-42as650

## HEVC conclusion remains open at silicon level

The model-specific operating instructions specify DVB-T/T2 MPEG2 and MPEG4-AVC (H.264), not HEVC. The firmware contains HEVC-related strings only in the factory/service executable `shipment`, and the extracted root filesystem scan found no filenames containing HEVC/H.265.

The reported SoC identifier MN2WS0280 now gives us a concrete next research target. We still need a reliable primary source for its codec/decoder capabilities and the exact tuner/demodulator capabilities. Do not equate the tuner module name with an HEVC decoder: broadcast demodulation and video decoding are distinct functions.

## Next tasks

1. Inspect the LA51 service manual's block diagram and A-board parts list to verify TNPH1077 and MN2WS0280.
2. Find an official or semiconductor-vendor document for MN2WS0280 that lists supported video codecs.
3. Identify the demodulator inside/alongside TDSA-G370D and its DVB-T2 transport-stream interface.
4. Inspect the model config and middleware for decoder selection; do not infer support from generic factory strings.
