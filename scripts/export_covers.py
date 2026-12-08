"""Export the five public SVG covers using Inkscape and verify PNG headers."""
from pathlib import Path
import struct
import subprocess
import hashlib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cover-exports"
NAMES = ("mental-health", "retail", "housing", "titanic", "search")

def main():
    OUT.mkdir(exist_ok=True)
    for name in NAMES:
        source = ROOT / "assets" / "covers" / (name + ".svg")
        target = OUT / (name + ".png")
        subprocess.run(["inkscape", str(source), "--export-type=png",
                        "--export-width=1280", "--export-height=640",
                        "--export-filename=" + str(target)], check=True)
        data = target.read_bytes()
        if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
            raise ValueError(f"{name}: invalid PNG header")
        if struct.unpack(">II", data[16:24]) != (1280, 640):
            raise ValueError(f"{name}: incorrect dimensions")
        if len(data) >= 1_000_000:
            raise ValueError(f"{name}: exceeds conservative 1 MB upload target")
        print(f"{target.name}: 1280x640, {len(data)} bytes, SHA256 {hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
