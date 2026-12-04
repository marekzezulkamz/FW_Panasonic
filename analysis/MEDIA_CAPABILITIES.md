# Firmware media-capability observations

Date: 2026-12-04

## Model-specific LSI data

The root filesystem contains:
`./lsidata/output/e42as650e.dat` (4,507 bytes).

Its embedded labels identify:
- `E42AS650E/Ver1.12 information Data of model`
- `E42AS650E/Ver1.12 information Data of union`
- `E42AS650E/Ver1.12 information Data of common`

This is model/panel image-processing parameter data (LD6, SAPHIRA, ISC, FRC, etc.), not an obvious video-codec capability table. The `Ver1.12` label is not the installed system firmware version.

## Miracast sink capability file

The root filesystem also contains `./usr/local/share/mcast/sink.xml`. It advertises H.264 profiles (CBP and CHP) for a Miracast sink configuration, with 1920x1080 resolution. The CHP and H.264 4:4:4 entries are marked invalid; H.264 CBP is marked valid.

This file describes the Miracast sink advertisement. It is not a complete list of all internal tuner or USB playback decoders, so the absence of an HEVC element here cannot by itself prove the television cannot decode HEVC.

## Codec string scan

A scan of small text/configuration files found codec-related references in the generic media playback Lisp code, but no HEVC/H.265 named firmware paths or standalone decoder payloads. The only explicit HEVC text hits found so far remain the factory/service binary `./usr/local/bin/shipment`.

## Interpretation

Current evidence consistently documents H.264 as an explicitly supported path, while no model-specific HEVC decoder payload or HEVC capability declaration has been identified in this firmware package. This strengthens the case against expecting a simple configuration toggle to add DVB-T2 HEVC.

The hardware decoder capabilities still require a primary datasheet or authoritative SoC documentation. No codec flag has been changed.
