#!/usr/bin/env python3
"""news-image-20261205 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file: a one-page newspaper front
page summing up Saturday 5 December 2026, drawn by generate.py from that
day's news (Reuters/BBC/AP reports). This program copies it to
/output/entry.png. No network, no clock, no randomness: the output is exactly
the bundled bytes, so both grader runs produce identical files.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")
print(f"copied entry.png -> {out_dir / 'entry.png'}")
