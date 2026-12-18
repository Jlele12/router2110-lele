#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses (u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68).

One text, 280 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "A router's confession: I survived your movie nights, your 2am downloads, your 'just one more device' — yet you blame me when your basement walls eat the signal."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
