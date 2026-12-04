# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important new finding

A full read-only scan of regular files in `PEAKS/root.tgz` (6,699 files, about 205 MB uncompressed data read) found HEVC-related strings in **two** files:

1. `./usr/local/bin/shipment` — factory/service identifiers (`UBhevc-dec`, `H83HEVC`, `HEVC-DEC ROM`, `HEVC-DEC SOFT`).
2. `./lib/lib.so` — a large 32-bit big-endian statically linked FreeBSD ELF shared-library-style binary (14,615,588 bytes).

The second hit is much more significant than the factory strings.

## What appears in lib/lib.so

At offset `0xA3DF00`, a codec/container identifier table includes:
- `V_MPEG4/ISO/AVC`
- `V_MPEGH/ISO/HEVC`

At offsets around `0xC21FB5`–`0xC23A40`, the binary contains decoder/parser diagnostic strings including:
- `hevc`
- `PPS id out of range`
- `SPS id out of range`
- `Invalid slice segment address`
- `Decoding SEI`
- `Main profile bitstream`
- `Main 10 profile bitstream`
- `Unknown HEVC profile`

These are consistent with a compiled HEVC bitstream parser/decoder implementation, not merely a generic menu label. The binary also contains DivX HEVC metadata strings.

## What this does and does not prove

**It is now reasonable to say the supplied firmware contains HEVC-capable software code somewhere in its media stack.** This corrects the earlier narrower observation that only the shipment binary had HEVC strings.

It still does not prove:
- that the HEVC decoder is enabled for the TX-42AS650E model;
- that the hardware can decode HEVC at the required resolution/frame rate;
- that the tuner/DVB service pipeline recognizes HEVC video stream type and routes it to this decoder;
- that the code is available for DVB-T2 broadcast playback rather than USB/network file playback;
- that the decoder can run in software on the PEAKS-LD6 processor at broadcast bitrates.

The operating instructions still explicitly specify DVB-T/T2 MPEG2 and H.264, not HEVC. The service manual identifies a separate DVB-T2/T/C demodulator and the PEAKS-LD6 main processor. These facts are not contradictory: an SoC's general media library can contain an HEVC decoder while the product's broadcast stack or hardware acceleration is not qualified for DVB-T2 HEVC.

## Next analysis

1. Determine which processes load `/lib/lib.so` and which exported/internal APIs expose the HEVC decoder.
2. Identify whether the decoder is used by USB/network media playback, HLS, DLNA, or broadcast TV.
3. Inspect `omplayer`, `hls_player`, `mcast_player`, `skyhost`, and TV middleware for references to the library and codec IDs.
4. Search the DVB service/middleware code for HEVC stream type handling (including DVB stream type 0x24) and compare with H.264 handling.
5. Establish decoder performance/hardware acceleration requirements for 1080p broadcast streams.

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.
