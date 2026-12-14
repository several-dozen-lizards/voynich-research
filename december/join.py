"""Reassemble downloaded ZIP parts in this folder using Python 3."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
for line in (root / "packages.sha256").read_text().splitlines():
    expected, name = line.split("  ")
    parts = sorted(root.glob(name + ".[0-9][0-9][0-9]"))
    if not parts:
        continue
    data = b"".join(part.read_bytes() for part in parts)
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f"Missing or damaged parts for {name}")
    target = root / name
    if target.exists() and target.read_bytes() != data:
        raise SystemExit(f"Move the existing {name} first")
    if not target.exists():
        target.write_bytes(data)
    print("Verified", name)
