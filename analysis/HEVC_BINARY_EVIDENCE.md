# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important findings

A read-only scan of the extracted firmware shows HEVC-related parsing code in the media library, but the platform's exposed playback decoder interface does not currently show an HEVC decoder type. Additional inspection of the DVB transport-stream path and Panasonic's own media-format table strengthens the negative evidence.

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

The following applications contain the literal runtime library path `/lib/lib.so`:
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

It also contains the generic error strings `Unsupported video codec`, `Unsupported video codec: 0x%x`, and `unknown stream type %X`.

A corresponding `VIDEO_CODEC_HEVC` identifier was not found in the scanned strings. This suggests that the hardware/platform decoder control interface exposed by this firmware may not provide an HEVC decoder mode. It is not definitive proof of absence: the interface could use a numeric value, another API, or a software decode path.

### 4. DVB transport-stream path

The same library includes DVB-T, DVB-T2 and DVB-C identifiers, DVB demultiplexer device paths (`/dev/dtv/demux0`, `/dev/dtv/demux%d`), and MPEG transport-stream demux diagnostics. It includes a TS demux diagnostic that prints the PMT `stream_type` and PID:
`stream=%d stream_type=%x pid=%x prog_reg_desc=%.4s`.

The firmware strings also include `unknown stream type %X` and `Unsupported video codec: 0x%x`. Static string inspection cannot establish which numeric stream types are accepted by the demuxer. No explicit HEVC-to-hardware-decoder mapping was identified in the available string tables.

The DVB standard uses TS `stream_type = 0x24` for HEVC video. ETSI TS 101 154, clause 5.14.1.9, specifies this mapping and the corresponding HEVC receiver decoding requirement.

### 5. Panasonic's official media-format list excludes HEVC

The TX-42AS650E eHELP/manual lists supported video codecs by container. For TS files it lists H.264 BP/MP/HP, MPEG1 and MPEG2; the other listed containers likewise do not list HEVC/H.265. This is independent of the DVB tuner path, but it confirms that Panasonic did not document HEVC as a supported Media Player codec for this generation.

The official Panasonic firmware page lists version 3.114 for TX-42AS650E and describes that release as improving network applications only.

### 6. Separate factory/service identifiers

The factory/service executable `/usr/local/bin/shipment` contains `UBhevc-dec`, `H83HEVC`, `HEVC-DEC ROM`, and `HEVC-DEC SOFT`. These may be generic factory diagnostics or identifiers; they do not prove that the production TV model has an enabled HEVC decoder.

## What this does and does not prove

**Proven from the supplied firmware files and official product documentation:**
- HEVC-related parser/codec code is present in `/lib/lib.so`.
- Several media applications reference that library.
- The visible platform decoder enum strings list MPEG2, MPEG4, H.264 and AVS, but no named HEVC decoder type.
- DVB-T2 demux support exists, but an explicit stream-type 0x24 to HEVC decoder route has not been identified.
- Panasonic's published media compatibility table for this model does not list HEVC, including for TS playback.

**Not proven:**
- that TX-42AS650E can decode HEVC in hardware or software at broadcast bitrates;
- that the HEVC code is reachable in the TV's normal media player;
- that the DVB/T2 service pipeline recognizes HEVC stream type `0x24` and routes it to a decoder;
- that a firmware-only change could add a missing decoder or hardware capability.

## Current assessment

The initial HEVC strings were a valid reason to investigate further, but they are not evidence that a usable DVB-T2 HEVC decoder exists. The absence of a named HEVC decoder interface, the unsupported-codec diagnostics, and Panasonic's published codec list make a firmware-only DVB-T2 HEVC enablement look unlikely. A missing hardware decode path cannot be created by changing a channel list or a simple configuration flag.

## Next analysis

1. Inspect the media library's codec dispatch and decoder ioctl/API paths to determine whether HEVC can reach a software or hardware decoder.
2. Trace the TV broadcast service path and search for explicit HEVC stream type `0x24` handling, beyond static strings.
3. Identify the PEAKS-LD6 decoder capabilities from authoritative hardware documentation, if available.
4. Only if a supported decode path is demonstrated, consider a non-flashable proof of concept.

## References

- Panasonic TX-42AS650E eHELP/manual, video format section (pages 125–127 and 164–165): https://www.manualslib.com/manual/973796/Panasonic-Tx-42as650e.html
- Panasonic official firmware information for TX-42AS650E, version 3.114: https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_03.html
- ETSI TS 101 154 V2.3.1, clause 5.14.1.9 (HEVC TS stream_type 0x24): https://www.etsi.org/deliver/etsi_ts/101100_101199/101154/02.03.01_60/ts_101154v020301p.pdf

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.