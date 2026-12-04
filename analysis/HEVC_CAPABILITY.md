# DVB-T2 HEVC feasibility — evidence update

Date: 2026-12-04

## Official model-specific specification

Panasonic's official operating instructions document TQB0E2402P4 includes TX-42AS650E in the supported model family. Its DVB notice specifies DVB-T/T2 services using MPEG2 and MPEG4-AVC (H.264), and does not list HEVC/H.265.

Official Panasonic PDF:
https://tda.panasonic-europe-service.com/docs/2z68149f70z3z3a7ddz656ez706466z23ze35781bec065938786b0b7df3fa4ca68287927f8/tsn3/data/EU/TX39AS650E/OI/920227/TQB0E2402P4.pdf

Relevant sections: page 3 (DVB notice) and page 21 (receiving systems).

This is strong evidence for the officially specified broadcast codec set. It is not, by itself, a full silicon-level proof that no HEVC decoder exists.

## What the supplied firmware actually contains

A read-only scan of the 14,260-member root filesystem found no file path containing `hevc` or `h265`.

The strings `UBhevc-dec`, `H83HEVC`, `HEVC-DEC ROM` and `HEVC-DEC SOFT` do occur inside:
`./usr/local/bin/shipment`

That executable is an ELF 32-bit big-endian statically linked FreeBSD 9.2 binary (191,724 bytes). The strings appear together in a block of factory/service identifiers. They are not separate decoder binaries or proof of a runtime decoder.

The correct interpretation is therefore narrower than the initial hypothesis: the factory/service executable knows these identifiers, but the firmware filesystem scan has not found an HEVC-named decoder payload. It remains possible that a component uses a different filename, but no such component has been identified.

## Current assessment

A firmware-only DVB-T2 HEVC enablement remains unproven and looks unlikely based on the official model specification and the lack of an identifiable decoder payload in the extracted filesystem.

Do not infer hardware support from strings in a factory executable. Before any code patch, identify the SoC and tuner/demodulator from reliable board/service documentation and trace the factory identifiers to their actual use.

No firmware was repacked or installed.
