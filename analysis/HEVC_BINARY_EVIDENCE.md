# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important findings

Read-only inspection now reaches the high-level DVB service parser in the firmware's Lisp middleware. This is stronger evidence than searching binary strings: the normal TV service parser explicitly enumerates supported video stream types, and HEVC stream type 0x24 is absent.

The evidence also shows that Panasonic used a separate HEVC hardware board in its 2014 AX800 flagship architecture. This supports a hardware-segmentation explanation, although it does not prove the exact silicon capability of every AS650 component.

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

The same library identifies itself as containing an FFmpeg/libavcodec build. This is evidence that generic HEVC codec code is bundled in the media library. It does not establish that the TV product can decode HEVC in real time.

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

It also contains `Unsupported video codec`, `Unsupported video codec: 0x%x`, and `unknown stream type %X`.

A corresponding named `VIDEO_CODEC_HEVC` identifier was not found. The interface could still use a numeric value or another API, so this absence is not definitive by itself.

### 4. Direct evidence from the DVB PMT parser

The firmware's TV channel/service middleware is in:
- `/usr/local/slisp/surfer/sc-fun.lsp`
- `/usr/local/slisp/const_rec/timeshift.lsp`

In `surfer/sc-fun.lsp`, the main PMT parser reads each elementary-stream `stream_type` into `stype`. Its video branch is explicitly:

```lisp
(case stype
  ((#x01 #x02 #x1b #x42) ...)
  ...)
```

These are MPEG-1 video, MPEG-2 video, H.264/AVC, and AVS. **The DVB HEVC stream type `#x24` is not in this video branch.**

The recording/timeshift PMT parser independently has a video branch for `#x01 #x02 #x1b` and also omits `#x24`.

This matters operationally: if a DVB-T2 service announces HEVC as stream type 0x24, this firmware's normal channel parser does not classify it as a video elementary stream, does not add it to the video-track list, and consequently does not select it as the service's video PID through this code path.

This is a concrete software limitation, not just missing marketing documentation. It could potentially be changed in the parser, but that alone would not create an HEVC decoder or the hardware path required to display the video.

### 5. Panasonic 2014 architecture comparison: AS650 vs AX800

A Panasonic 2014 technical/function guide describes the AX800's HEVC architecture:
- AX800 uses a PEAKS PRO4 main processor.
- A separate HE board is dedicated to H.265/HEVC decoding.
- The guide states that the HE board handles H.265/HEVC media input from network or USB/SD and sends decoded video back into the display pipeline.

The same guide's model/SoC comparison lists PEAKS LD6 for the AS630/AS660/AS650 family, and PEAKS PRO4 for AS800/AX800. The AX800 is explicitly shown with a separate HE board.

This is strong circumstantial evidence that Panasonic did not treat the AS650's LD6 platform as equivalent to the AX800 HEVC solution. It does not prove LD6 is physically incapable of every form of HEVC decoding; it shows the documented 2014 HEVC implementation used additional hardware on a different platform.

### 6. Independent contemporary reporting and the commercial-support hypothesis

A 2016 Lupa.cz survey of DVB-T2/HEVC televisions explains that many early DVB-T2 televisions from around 2014 only supported H.264 and could not be upgraded to HEVC without hardware changes. It also distinguishes Panasonic's HEVC-capable Ultra HD ranges from Full HD models in later generations.

This supports part of the user's hypothesis: published compatibility and firmware policy can reflect product segmentation and commercial choices. However, the AS650 firmware's own PMT parser omission and the AX800's dedicated HE board are technical evidence beyond a simple decision not to publish an update.

### 7. Official product documentation

The TX-42AS650E eHELP/manual lists supported video codecs by container. For TS files it lists H.264 BP/MP/HP, MPEG1 and MPEG2; it does not list HEVC.

The official Panasonic firmware page lists version 3.114 for TX-42AS650E and describes that release as improving network applications only.

These documents are useful evidence of what Panasonic supported and qualified, but are not treated as conclusive proof of the physical limits of the hardware.

### 8. Separate factory/service identifiers

The factory/service executable `/usr/local/bin/shipment` contains `UBhevc-dec`, `H83HEVC`, `HEVC-DEC ROM`, and `HEVC-DEC SOFT`. These may be generic factory diagnostics or identifiers; they do not prove that the production AS650 has an enabled HEVC decoder.

## What this does and does not prove

**Proven from the supplied firmware files:**
- HEVC-related parser/codec code is present in `/lib/lib.so`.
- Several media applications reference that library.
- The exposed named decoder identifiers list MPEG2, MPEG4, H.264 and AVS, but no named HEVC decoder.
- The main DVB TV-service PMT parser explicitly omits stream type 0x24 from its supported video-stream branch.
- The timeshift/recording PMT parser also omits stream type 0x24.

**Supported by contemporary Panasonic platform documentation:**
- AS650 uses the PEAKS-LD6 platform.
- AX800 uses PEAKS-PRO4 and a separate HE board dedicated to H.265/HEVC media decoding.
- Panasonic's published 2014 HEVC architecture therefore differs materially from the AS650 platform.

**Not proven:**
- that the LD6 silicon is physically incapable of HEVC software or hardware decoding;
- that no undocumented numeric HEVC decoder API exists;
- that a different regional firmware or later model firmware could not expose a compatible path;
- that patching the PMT parser would be sufficient to decode and display HEVC.

## Current assessment

The user's commercial-segmentation hypothesis is plausible as part of the product strategy, and official support statements should not be mistaken for a complete silicon capability disclosure. However, we now have direct source-level evidence that the supplied AS650 firmware's DVB service parser does not recognize HEVC stream type 0x24 as video. Panasonic's 2014 AX800 architecture also used a separate HE board for HEVC on a different main-processor platform.

Therefore the most likely situation is not merely an intentionally hidden menu flag. A working DVB-T2 HEVC solution would need, at minimum, a modified DVB PMT/service parser and a proven decoder path. The current firmware evidence does not establish that the latter exists.

## Next analysis

1. Trace the decoder control calls from the PMT parser to the video device and determine whether any numeric HEVC codec value is accepted.
2. Compare the AS650 rootfs with an AX800/CX-series HEVC-capable firmware if a legally obtained update archive can be sourced.
3. Identify the PEAKS-LD6 media-engine capabilities from authoritative component documentation.
4. Only if a supported decode path is demonstrated, consider a non-flashable proof of concept.

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.

## References

- Panasonic 2014 TV technical/function guide, AX800 HE board and model/SoC comparison: https://www.scribd.com/document/463387164/vdocuments-mx-2014-lcd-tv-lcd-tv-1-2-1lineup-and-monitor-mode-face-recognition
- Lupa.cz, DVB-T2/HEVC TV survey (14 April 2016): https://www.lupa.cz/clanky/budte-pripraveni-na-budoucnost-prehled-tv-s-tunery-dvb-t2-s2-hevc/
- Panasonic TX-42AS650E eHELP/manual, video format section: https://www.manualslib.com/manual/973796/Panasonic-Tx-42as650e.html
- Panasonic official firmware information for TX-42AS650E, version 3.114: https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_03.html
- ETSI TS 101 154 V2.3.1, clause 5.14.1.9 (HEVC TS stream_type 0x24): https://www.etsi.org/deliver/etsi_ts/101100_101199/101154/02.03.01_60/ts_101154v020301p.pdf

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.