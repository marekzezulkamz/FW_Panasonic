# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important findings

A read-only inspection of the extracted firmware has found HEVC parser/codec code in the media library, but the normal DVB service parser explicitly excludes HEVC stream type 0x24. The 2014 Panasonic platform comparison also shows that AS650 used PEAKS-LD6 while AS800/AX800 used PEAKS-Pro4. AX800 had a separate HEVC board for media-player playback, not evidence of DVB-T2 HEVC support.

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

The same library identifies itself as containing an FFmpeg/libavcodec build. This establishes that HEVC-related codec code is bundled in the general media library, but does not establish that the TV can decode HEVC in real time.

### 2. Media applications reference the library

The following applications contain the literal runtime library path `/lib/lib.so`:
- `/usr/local/bin/omplayer`
- `/usr/local/bin/hls_player`
- `/usr/local/bin/mcast_player`
- `/usr/local/bin/surfer`
- `/usr/local/bin/ruiplay2`

This connects the library to the media playback stack, but does not identify which app actually invokes the HEVC parser or whether the relevant functions are reachable.

### 3. Direct DVB PMT parser evidence — HEVC is not recognized

The extracted file `/usr/local/slisp/surfer/sc-fun.lsp` contains the main DVB PMT parser. Its video stream-type dispatch is an explicit Lisp `case` at line 151:

```lisp
(case stype
  ((#x01 #x02 #x1b #x42) ...))
```

The parser accepts MPEG-1 video (0x01), MPEG-2 video (0x02), AVC/H.264 (0x1B), and AVS (0x42). It does not include HEVC stream_type 0x24. No `#x24` occurrence was found in the TV's SLisp/GLisp application sources during a recursive search.

The simplified PMT parser at lines 304–305 likewise accepts only 0x01, 0x02 and 0x1B as video PID candidates. The recording/timeshift PMT parser in `/usr/local/slisp/rsv_exec/rec_exec.lsp` contains a corresponding codec-selection implementation. The active DVB service code later passes the selected stream codec to `set-video-codec`; therefore this is not merely a display-label omission.

This is strong evidence that the shipped 3.114 broadcast application does not recognize a DVB HEVC elementary stream as a video track. A code change could potentially add PMT recognition, but that alone would not create a decoder or hardware acceleration.

### 4. Platform comparison: AS650 versus AX800

Panasonic's 2014 LCD TV Function Guide (order ITD1404901GE, Europe/CIS model comparison) identifies the main SoCs:
- AS650/AS640 family: PEAKS-LD6
- AS800: PEAKS-Pro4
- AX800: PEAKS-Pro4

The same guide's AX800 signal-processing section says that the 4K AX800 has a separate HE board used only to decode H.265/HEVC media-player input from network or USB/SD. The decoded output is returned to the main signal path. This is a distinct hardware board, not simply a firmware flag.

Important nuance: this AX800 HE board is described for media playback. It is not evidence that AX800's DVB-T2 tuner supports HEVC. Contemporary Czech compatibility reporting lists only TX-55AX900, TX-65AX900 and TX-85X940E as 2014 Panasonic DVB-T2/HEVC models; it does not list AS650 or AX800.

### 5. Decoder interface evidence is a warning sign

The library contains video decoder type identifiers:
- `VIDEO_CODEC_NONE`
- `VIDEO_CODEC_AVS`
- `VIDEO_CODEC_MPEG4`
- `VIDEO_CODEC_H264`
- `VIDEO_CODEC_MPEG2`

It also contains `Unsupported video codec`, `Unsupported video codec: 0x%x`, and `unknown stream type %X`.

A named `VIDEO_CODEC_HEVC` identifier was not found. This suggests that the exposed hardware decoder interface may not offer an HEVC mode. It is not definitive proof of absence because an API could use numeric values or another path.

### 6. Published codec and compatibility information

Panasonic's published TX-42AS650E media compatibility table does not list HEVC/H.265 for its supported containers, including TS.

Independent Czech compatibility reporting from 2018 lists Panasonic 2014 DVB-T2/HEVC models as TX-55AX900, TX-65AX900 and TX-85X940E. It says Panasonic's 2014/2016 HEVC support was restricted to selected 4K models. This supports the conclusion that AS650 was not qualified for DVB-T2/HEVC.

## What this does and does not prove

**Established:**
- HEVC-related parser/codec code is present in the general media library.
- The shipped DVB PMT parser's explicit video-codec case excludes stream_type 0x24.
- The simplified PMT parser also excludes 0x24.
- AS650's 2014 platform uses PEAKS-LD6; AS800/AX800 use PEAKS-Pro4.
- AX800 has a separate HE board for HEVC media playback; that board is not evidence of DVB HEVC support.
- Published 2014 Panasonic DVB-T2/HEVC compatibility lists do not include AS650.

**Not established:**
- Whether the PEAKS-LD6 silicon contains any dormant HEVC decode capability.
- Whether the general FFmpeg-derived library can software-decode HEVC at broadcast frame rate on LD6.
- Whether an unlisted numeric hardware decoder API exists.
- Whether a different Panasonic firmware branch for an LD6-based model contains a usable HEVC path.

## Current assessment

A simple configuration change is now very unlikely to enable DVB-T2 HEVC on TX-42AS650E. At minimum, the broadcast PMT parser would need modification. More importantly, the actual video decoder must support HEVC at the required resolution, frame rate, bit depth and bitrate. The evidence currently points toward an intentional hardware/platform segmentation rather than merely a hidden menu option.

The remaining useful research is to compare exact decoder APIs and firmware from a known HEVC-capable Panasonic platform, and to establish PEAKS-LD6 hardware decode capability from reliable documentation. No firmware patch or installation should be attempted before that.

## References

- Panasonic 2014 LCD TV Function Guide, order ITD1404901GE, model comparison and AX800 HE board description: https://www.scribd.com/document/532683437/2014lcd-technical-guide-v2-201405
- Televizniweb.cz, Panasonic DVB-T2/HEVC model history (2018): https://televizniweb.mediar.cz/2018/06/prechazite-na-ceske-dvb-t2hevc-zkontrolujte-si-kompatibilitu-sveho-starsiho-televizoru/
- Lupa.cz, contemporary DVB-T2/HEVC comparison (2016): https://www.lupa.cz/clanky/budte-pripraveni-na-budoucnost-prehled-tv-s-tunery-dvb-t2-s2-hevc/
- ETSI TS 101 154 V2.3.1, clause 5.14.1.9 (HEVC TS stream_type 0x24): https://www.etsi.org/deliver/etsi_ts/101100_101199/101154/02.03.01_60/ts_101154v020301p.pdf

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.