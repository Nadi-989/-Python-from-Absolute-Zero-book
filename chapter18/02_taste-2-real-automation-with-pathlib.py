"""Chapter 18: The Road Ahead
Taste 2: Real Automation with pathlib

Example from "Python from Absolute Zero".
"""

from pathlib import Path
from collections import Counter

folder = Path(".")                     # the current folder
files = [p for p in folder.iterdir() if p.is_file()]

by_type = Counter(p.suffix or "(none)" for p in files)
total_kb = sum(p.stat().st_size for p in files) / 1024

print(f"{len(files)} files, {total_kb:.0f} KB total")
for ext, count in by_type.most_common():
    print(f"  {ext:<8} x{count}")
