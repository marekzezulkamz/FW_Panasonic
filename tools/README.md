# Analysis tools

Use read-only inspection first. Keep original firmware archives unchanged and store working copies outside the public Git repository.

## Recommended baseline commands

### Inventory and hashes (Python 3)

```python
from pathlib import Path
import hashlib, zipfile

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for name in ("P145_3114.zip", "vystup(1).zip"):
    p = Path(name)
    if not p.exists():
        print(name, "MISSING")
        continue
    print(name, p.stat().st_size, sha256(p))
    if zipfile.is_zipfile(p):
        with zipfile.ZipFile(p) as z:
            for item in z.infolist():
                print(item.filename, item.file_size, item.compress_size)
```

### Linux file identification

```sh
file -- *
sha256sum P145_3114.zip vystup\(1\).zip
```

Do not run unknown executables from firmware archives. Prefer source-reviewed tools and isolated analysis environments.
