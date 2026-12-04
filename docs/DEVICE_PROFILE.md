# Device profile — Panasonic TX-42AS650E

## Known starting information

| Item | Value | Evidence |
|---|---|---|
| Model | TX-42AS650E | Reported by owner |
| Installed firmware | 3.114 | Reported by owner |
| Research target label | 3.115 | Project goal |
| DVB-T2 HEVC reception | Not established | Requires tuner, demodulator and decoder evidence |

## Critical distinction: HEVC playback vs broadcast reception

A television playing an HEVC file from USB does not prove that its broadcast tuner path can receive DVB-T2 services encoded in HEVC. These can use different software paths and hardware blocks.

For DVB-T2 HEVC, establish at least:
1. tuner and DVB-T2 demodulator support;
2. transport-stream and service-information handling;
3. HEVC video decoder support in the SoC or a dedicated decoder;
4. firmware drivers, middleware, licensing/configuration and regional service tables.

Strings such as `HEVC` in a binary or library are only clues. They are not proof that the specific TV hardware can decode DVB-T2 HEVC.

## Hardware identification tasks

- Find the exact main-board identifier and board revision from service documentation or firmware metadata.
- Identify the main SoC and its documented codec capabilities.
- Identify the tuner/demodulator part and supported DVB standards.
- Determine whether HEVC decode is implemented in silicon, a separate chip, or not present.
- Record any regional/model variants carefully; do not assume that a nearby AS650 model has identical hardware.

## Evidence required before a firmware modification

No codec-related firmware patch should be proposed until the hardware path is identified and the relevant binaries/configuration are located. If the required decoder hardware is absent, a software-only firmware update cannot add it.
