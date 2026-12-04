#!/usr/bin/env python3
"""Read-only inventory and SHA-256 reporting for Panasonic update archives."""
from __future__ import annotations
import argparse
import hashlib
import tarfile
import zipfile
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect(path: Path) -> None:
    print(f"\nFILE {path} size={path.stat().st_size} sha256={sha256(path)}")
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            bad = z.testzip()
            print(f"ZIP entries={len(z.infolist())} integrity={'OK' if bad is None else 'BAD: '+bad}")
            for item in z.infolist():
                print(f"  {item.filename}\t{item.file_size}\tcompressed={item.compress_size}")
                if item.filename.lower().endswith((".tgz", ".tar.gz")):
                    data_path = path.parent / (path.stem + "_" + Path(item.filename).name)
                    data_path.write_bytes(z.read(item))
                    inspect_tar(data_path)
    elif tarfile.is_tarfile(path):
        inspect_tar(path)


def inspect_tar(path: Path) -> None:
    print(f" TAR {path.name} sha256={sha256(path)}")
    with tarfile.open(path, "r:*") as t:
        members = t.getmembers()
        print(f" TAR members={len(members)}")
        for m in members:
            if m.isfile():
                print(f"  {m.name}\t{m.size}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("archives", nargs="+", type=Path)
    args = parser.parse_args()
    for path in args.archives:
        if not path.is_file():
            print(f"MISSING {path}")
            continue
        inspect(path)


if __name__ == "__main__":
    main()
