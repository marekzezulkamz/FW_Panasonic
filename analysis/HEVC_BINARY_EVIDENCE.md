# HEVC binary evidence — root filesystem 3.114

Date: 2026-12-04

## Important findings

A read-only inspection of the extracted firmware has found HEVC parser/codec code in the media library, but the normal DVB service parser explicitly excludes HEVC stream type 0x24. A Panasonic 2014 technical-guide comparison gives particularly useful hardware evidence: the AX630 uses PEAKS-LD6 and is marked HEVC Codec = N, while the AX800 uses PEAKS-Pro4 and is marked HEVC Codec = Y. The AX900 uses PEAKS-Pro5 and is also marked Y.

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

The extracted file `/usr/local/slisp/surfer/sc-fun.lsp` contains the main DVB PMT parser. Its video stream-type dispatch is an explicit Lisp `case`:

```lisp
(case stype
  ((#x01 #x02 #x1b #x42) ...))
```

The parser accepts MPEG-1 video (0x01), MPEG-2 video (0x02), AVC/H.264 (0x1B), and AVS (0x42). It does not include HEVC stream_type 0x24. The simplified PMT parser accepts only 0x01, 0x02 and 0x1B as video PID candidates. The recording/timeshift PMT parser in `/usr/local/slisp/rsv_exec/rec_exec.lsp` also accepts only 0x01, 0x02 and 0x1B in its video selection case. No `#x24` occurrence was found in the relevant TV SLisp sources during recursive search.

The selected video codec is later passed to `set-video-codec`; therefore this is not merely a display-label omission. A code change could potentially add PMT recognition, but that alone would not create a decoder or hardware acceleration.

### 4. Platform comparison: strong LD6 vs Pro4/Pro5 evidence

A Panasonic 2014 LCD technical guide comparison table lists:
- AX630: Main SoC PEAKS-LD6; HEVC Codec = N.
- AX800: Main SoC PEAKS-Pro4; HEVC Codec = Y.
- AX900: Main SoC PEAKS-Pro5; HEVC Codec = Y.

This is the strongest evidence found so far that the LD6 platform used in the AS650 generation is not HEVC-capable in Panasonic's product implementation. AX630 is especially useful as a same-generation comparison because it is explicitly paired with LD6 and marked no HEVC. AS650 is also identified with LD6 in the platform documentation. This makes a simple hidden software switch substantially less likely.

The comparison table establishes Panasonic's product-level capability matrix, not necessarily every theoretical capability of the silicon. It does not prove that no software decoder could run at lower resolutions or frame rates. It does strongly suggest that the production LD6 platform was not qualified or equipped for HEVC playback.

The AX800 has a separate HE board for HEVC media-player input in the technical guide. That is a separate hardware feature and does not prove DVB-T2 HEVC reception. AX900 uses the more capable Pro5 platform and is among Panasonic's 2014 DVB-T2/HEVC models.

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

Independent Czech compatibility reporting says Panasonic's 2014 DVB-T2/HEVC support was restricted to selected 4K models. It lists TX-55AX900, TX-65AX900 and TX-85X940E, not AS650.


### 7. Strong external confirmation: Panasonic's stated hardware limitation

A Panasonic Poland customer-service reply was reproduced in a 2021 Elektroda forum post in response to a question specifically about 2014 VIERA televisions (the question named TX-47AS750E and asked about the 2014 models generally). The quoted response states:

- pre-2016 Panasonic TVs support DVB-T2 only with MPEG-4/H.264;
- they do not support DVB-T2 with HEVC/H.265;
- Panasonic said this cannot be corrected by a firmware update;
- implementing DVB-T2 HEVC requires hardware changes, and Panasonic recommended an external tuner.

This is a user-posted reproduction of a customer-service email, not a directly hosted Panasonic support bulletin. It is nevertheless directly relevant to the same 2014 product generation and aligns with the LD6 hardware matrix and the AS650 PMT parser evidence. It is the strongest external confirmation found so far that a software-only 3.115 is not a realistic route to native DVB-T2 HEVC on the AS650.

### 8. P145 firmware-family lead — useful for comparison, not cross-flashing

Panasonic's official download pages show:
- AS650/AS640/AS740 family: P145_3114.zip, version 3.114, dated 21 Apr 2020.
- AX630 family: P145_3523.zip, version 3.523, dated 21 Apr 2020.

Both packages carry the P145 family prefix, so the AX630 archive is a useful candidate for a read-only comparison of common firmware components and platform-specific differences. It does **not** establish that the packages are interchangeable: the official page lists distinct model families, and no cross-model installation should be attempted. AX630 is independently documented as PEAKS-LD6 and HEVC Codec = N, so its later firmware is not evidence that HEVC can be enabled on LD6.



### 9. Board-level evidence: AX800 HEVC playback needs a separate HE board

The 2014 Panasonic technical guide's AX800 signal-processing section describes a dedicated HE board whose sole role is decoding H.265/HEVC. The guide traces HEVC media-player input from network or USB/SD through the PEAKS IC to that separate HE board, then back into the video path. It also includes a dedicated HE-board troubleshooting procedure and states that isolating the HE board leaves the television otherwise operational except for H.265/HEVC movie playback.

This matters because it demonstrates that even Panasonic's HEVC-capable 2014 AX800 did not rely on an ordinary software toggle in the general PEAKS platform: it used additional decoding hardware. The AS650 service-manual block diagram identifies PEAKS-LD6 as its main processing IC and does not show an equivalent HE decoder board. The technical guide's lineup comparison marks LD6 as HEVC Codec = N, while Pro4/Pro5 models are marked Y.

This is strong board-level evidence against the idea that adding a few parser branches or copying a library into AS650 firmware could enable full-speed HEVC playback. It does not exclude experimental low-resolution CPU software decoding in principle, but there is currently no evidence that the AS650's processor can sustain the Czech DVB-T2 HEVC Main/Main10 broadcast profiles at real-time frame rate.

### 10. Firmware archive comparison status

The official Panasonic AX630 page confirms the P145_3523.zip archive name and exact size (94,976,943 bytes); the AS650 family page confirms P145_3114.zip and size (94,547,282 bytes). The Panasonic pages identify separate supported model lists. The firmware payload for AX630 has not yet been obtained into this analysis workspace, so no binary-level diff between P145_3523 and P145_3114 is claimed here. The next valid comparison requires obtaining the AX630 archive and verifying its hash and extracted contents before comparing files. No third-party or guessed download URL has been treated as an official source.

## Offline testing: what can be tested without risking the TV

A proposed firmware 3.115 can and should be tested extensively on a PC before any installation. This can catch software, packaging, and compatibility mistakes, but cannot prove that the physical LD6 chip will decode HEVC correctly.

Planned test gates:

1. **Baseline integrity:** retain original archive and extracted payload hashes; verify every modified file against a manifest.
2. **Static analysis:** compare original and modified files, inspect ELF headers/architecture, symbol/string tables, file permissions, symlinks, and dependencies. Reject any unexpected binary or boot-chain changes.
3. **SLisp parser unit tests:** isolate the PMT stream-type dispatch logic and test synthetic PMTs containing MPEG-2 (0x02), AVC (0x1B), HEVC (0x24), audio, subtitles, malformed descriptors, duplicate PIDs, and unknown stream types. Verify expected track selection and error handling. These tests can validate the parser change but not decoder operation.
4. **Fuzz/regression tests:** feed generated and malformed PMT/TS metadata into a host-side harness or faithful parser port; use sanitizers on the host-side harness to find bounds and logic errors.
5. **Media sample tests:** validate HEVC elementary streams and transport streams with independent tools (for example ffprobe/ffmpeg) to ensure the test vectors are well-formed. This checks inputs, not Panasonic hardware.
6. **Firmware package validation:** verify archive structure, exact expected file list, offsets, sizes, checksums, and update metadata. Determine whether SDDL.SEC is signed/encrypted and whether the updater enforces model IDs and cryptographic authentication. Never bypass these protections just to make a package appear installable.
7. **Emulation limits:** the firmware binaries identify a 32-bit big-endian FreeBSD executable with an unusual machine ID (ELF e_machine 0x1040). No validated emulator for the complete Panasonic PEAKS-LD6 SoC and its proprietary peripherals is currently available. Generic CPU emulation would not simulate the tuner, demux hardware, video decoder, panel, or secure updater. Therefore no PC-only test can certify safe boot or real HEVC decoding on the TV.
8. **Release gate:** do not install unless there is a known recovery method, verified model-specific update authentication, a complete original firmware backup/recovery route, and convincing evidence that the LD6 hardware actually supports the target HEVC profile and bitrate. At present these conditions are not met.

The safe and useful target is to produce a PC-tested analysis build or patch set first, not a flashable SDDL.SEC. A package that passes host tests is not automatically safe to flash.

## Current assessment

A simple configuration change is very unlikely to enable DVB-T2 HEVC on TX-42AS650E. The broadcast PMT parser excludes stream_type 0x24, and Panasonic's own 2014 platform matrix marks the LD6-based AX630 as having no HEVC codec while Pro4/Pro5 products are marked yes. The evidence now points more strongly to product/hardware segmentation than to a hidden menu option.

The remaining useful research is to compare exact decoder APIs and firmware from a known HEVC-capable Panasonic platform, and to establish the LD6's hardware decode capability from reliable documentation. No firmware patch or installation should be attempted before that.

## References

- Panasonic official AX630 firmware page (P145_3523.zip, version 3.523) and official AS650-family firmware page (P145_3114.zip, version 3.114): https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_06.html and https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_03.html
- Elektroda forum post reproducing a Panasonic Poland customer-service response that pre-2016 models require hardware changes for DVB-T2 HEVC (see post #16): https://www.elektroda.com/rtvforum/topic3660700.html
- Panasonic 2014 LCD technical guide (AX800 HE board is dedicated to H.265/HEVC playback; LD6 lineup marked HEVC N): https://www.scribd.com/document/532683437/2014lcd-technical-guide-v2-201405
- Panasonic TX-42AS650L service manual block diagram showing PEAKS-LD6 as main IC and no separate HE board: https://www.manualslib.com/manual/2678110/Panasonic-Tc-42as650l.html?page=28
- Panasonic 2014 LCD technical guide comparison (AX630 LD6 / HEVC N; AX800 Pro4 / HEVC Y; AX900 Pro5 / HEVC Y): https://www.jabse.com/L3BhbmFzb25pYy9MQ0QvMjAxNCBUZWNoIFRyYWluaW5nLzIwMTRsY2RfdGVjaG5pY2FsX2d1aWRlX2F4OTAwX25vdjIwMTQucGRm
- Panasonic official AX800 firmware information; version 3.115 is listed for AX800 in 2015, distinct from any proposed custom AS650 firmware: https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_05.html
- Panasonic official AX900 firmware information: https://av.jpn.support.panasonic.com/support/global/cs/tv/download/fw/eu_2014/down_eu_uk_cis_07.html
- Televizniweb.cz, Panasonic DVB-T2/HEVC model history (2018): https://televizniweb.mediar.cz/2018/06/prechazite-na-ceske-dvb-t2hevc-zkontrolujte-si-kompatibilitu-sveho-starsiho-televizoru/
- ETSI TS 101 154 V2.3.1, clause 5.14.1.9 (HEVC TS stream_type 0x24): https://www.etsi.org/deliver/etsi_ts/101100_101199/101154/02.03.01_60/ts_101154v020301p.pdf

No binaries have been patched, replaced or executed. No firmware has been repacked or installed.

### 11. Cross-check against the AS650 service-manual block diagram

The TX-42AS650L service-manual block diagram identifies the tuner interface and the PEAKS-LD6 as the main digital processing IC. The main block diagram also shows the board-level memory and interfaces, but no dedicated HEVC decoder board or separate H.265 processing path. The companion block diagram identifies the same PEAKS-LD6 on the A-board.

This independently corroborates the 2014 Panasonic technical guide: the HEVC-capable AX800 has a dedicated HE board, while the AS650 design is built around LD6 without an equivalent decoder board. The technical guide explicitly says that the AX800 HE board operates only for H.265/HEVC and that disconnecting it leaves the TV working except for H.265 playback.

Sources:
- Panasonic TX-42AS650L service-manual main block diagram (page 28): https://www.manualslib.com/manual/2678110/Panasonic-Tc-42as650l.html?page=28
- Panasonic TX-42AS650L service-manual block diagram 2/2 (page 30): https://www.manualslib.com/manual/2678110/Panasonic-Tc-42as650l.html?page=30
- Panasonic 2014 LCD technical guide, AX800 video processing / HE board description: https://www.scribd.com/document/532683437/2014lcd-technical-guide-v2-201405

This is now a board-level negative finding, not merely an inference from missing codec strings. It does not prove that experimental CPU-only HEVC decoding is mathematically impossible, but it does show that the AS650 lacks the dedicated hardware path Panasonic used for HEVC on the AX800.


### 12. Host-side PMT regression model executed

Added `tools/test_pmt_stream_types.py` to make the observed 3.114 stream-type dispatch explicit and repeatable on a normal PC. The script tests the main PMT case, simplified PMT case, and recording/timeshift case against known DVB stream_type values, including HEVC 0x24.

Execution result in the analysis environment:
- 4 tests passed.
- HEVC 0x24 is rejected by all three observed dispatch tables.
- MPEG-1, MPEG-2 and AVC are accepted in the relevant tables.
- Audio/private-data stream types in the test vector are not misclassified as video.

Important limitation: this is a host-side regression model transcribed from the inspected SLisp clauses. It is not the Panasonic SLisp interpreter, does not execute the TV's original parser, and does not demonstrate a working decoder. It proves the documented parser gap is reproducible and gives us a safe baseline for evaluating any proposed parser change.
