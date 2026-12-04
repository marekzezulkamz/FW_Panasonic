# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important findings

A read-only scan of the extracted firmware shows HEVC-related code in the media library, but the platform's exposed playback decoder interface does not currently show an HEVC decoder type.

### 1. HEVC code in `/lib/lib.so`

The 14,615,588-byte `lib.so` is a 32-bit big-endian statically linked FreeBSD ELF binary.

At offset `0xA3DF00`, a codec/container identifier table includes:
- `V_MPEG4/ISO/AVC`
- `V_MPEGH/ISO/HEVC`

At offsets around `0xC21FB5`–`0xC23A40`, it contains HEVC parser/decoder diagnostics:
- `hevc`
- `PPS id out of range`
- `SPS id out of range`
- `Invalid slice segment address`
- `Decoding SEI`
- `Main profile bitstream`
- `Main 10 profile bitstream`
- `Unknown HEVC profile`

The same library identifies itself as containing an FFmpeg/libavcodec build. This is strong evidence that the general media library includes HEVC bitstream parsing/codec code. It does not by itself establish that the TV product can decode HEVC in real time.

### 2. Media applications reference the library

The following statically linked FreeBSD applications contain the literal runtime library path `/lib/lib.so`:
- `/usr/local/bin/omplayer`
- `/usr/local/bin/hls_player`
- `/usr/local/bin/mcast_player`
- `/usr/local/bin/surfer`
- `/usr/local/bin/ruiplay2`

This connects the library to the media playback stack, but does not yet identify which app actually invokes the HEVC parser or whether the relevant functions are reachable.

### 3. Decoder interface evidence is a warning sign

The same library contains the following video decoder type identifiers:
- `VIDEO_CODEC_NONE`
- `VIDEO_CODEC_AVS`
- `VIDEO_CODEC_MPEG4`
- `VIDEO_CODEC_H264`
- `VIDEO_CODEC_MPEG2`

It also contains the generic error strings `Unsupported video codec` and `Unsupported video codec: 0x%x`.

A corresponding `VIDEO_CODEC_HEVC` identifier was not found in the scanned strings. This suggests that the hardware/platform decoder control interface exposed by this firmware may not provide an HEVC decoder mode. It is not definitive proof of absence: the interface could use a numeric value, another API, or a software decode path. However, it is materially more cautious evidence than simply seeing HEVC parser strings.

### 4. Separate factory/service identifiers

The factory/service executable `/usr/local/bin/shipment` contains `UBhevc-dec`, `H83HEVC`, `HEVC-DEC ROM`, and `HEVC-DEC SOFT`. These may be generic factory diagnostics or identifiers; they do not prove that the production TV model has an enabled HEVC decoder.

## What this does and does not prove

**Proven from the supplied firmware files:**
- HEVC-related parser/codec code is present in `/lib/lib.so`.
- Several media applications reference that library.
- The visible platform decoder enum strings list MPEG2, MPEG4, H.264 and AVS, but no named HEVC decoder type.

**Not proven:**
- that TX-42AS650E can decode HEVC in hardware or software at broadcast bitrates;
- that the HEVC code is reachable in the TV's normal media player;
- that the DVB/T2 service pipeline recognizes HEVC stream type `0x24` and routes it to a decoder;
- that a firmware-only change could add a missing decoder or hardware capability.

The official operating instructions for this model family list DVB-T/T2 services using MPEG2 and MPEG4-AVC (H.264), not HEVC. Panasonic's official firmware page lists version 3.114 for TX-42AS650E and describes that release as improving network applications only. Those official product statements weigh against assuming DVB-T2 HEVC support.

## Current assessment

The initial HEVC strings were a valid reason to investigate further, but they are not evidence that a usable DVB-T2 HEVC decoder exists. The decoder API strings are a warning sign. At this point, the probability of enabling Czech DVB-T2 HEVC by a simple firmware configuration change looks low.

## Next analysis

1. Inspect the media library's codec dispatch and decoder ioctl/API paths to determine whether HEVC can reach a software or hardware decoder.
2. Trace the TV broadcast service path and search for explicit HEVC stream type `0x24` handling.
3. Identify the PEAKS-LD6 decoder capabilities from authoritative hardware documentation, if available.
4. Only if a supported decode path is demonstrated, consider a non-flashable proof of concept.

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.