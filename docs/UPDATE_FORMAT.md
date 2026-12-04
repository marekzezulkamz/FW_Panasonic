# Panasonic update package — format investigation

## Inputs reported by owner

- Original package: `P145_3114.zip`
- Extracted output: `vystup(1).zip`
- Model: TX-42AS650E
- Version: 3.114

The archives are not attached to this repository yet. The inventory below must be populated from direct inspection; no file layout or cryptographic properties are assumed.

## Required first-pass inventory

For each supplied archive, record:
- exact filename, byte size and SHA-256;
- archive/container type and compression;
- complete path listing;
- file signatures (magic bytes), not just extensions;
- timestamps and version/model strings where present;
- relationship between the original package and extracted output.

Keep the original archives unchanged. Work on copies.

## Update trust and packaging

Extraction alone does not establish that an image can be reconstructed or accepted by the television. The update process may validate integrity, authenticity, model identifiers, version constraints, or signed metadata. These checks must be understood from documented behavior and benign static analysis before any repackaging is attempted.

This project will not treat bypassing secure-update validation as an acceptable shortcut. Do not create or distribute a purportedly installable image until its origin, integrity, compatibility and recovery path are established.

## Suggested analysis sequence

1. List ZIP entries and inspect archive metadata.
2. Identify any nested archives and their formats.
3. Inspect text manifests and update metadata.
4. Identify binary payload formats and their headers.
5. Calculate hashes and maintain a file-to-container map.
6. Compare against another official firmware package if one becomes available.
7. Document what is known, inferred and still unknown.

## Result template

| Path | Size | Type/signature | SHA-256 | Interpretation | Confidence |
|---|---:|---|---|---|---|
| _pending_ | | | | | |
