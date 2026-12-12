# One-line excuse entry: writes the entry text to /output/entry.txt.
import os

TEXT = "It works on my machine: mine still runs DEBUG=true, a timezone from 2019, and one undocumented env var named FINAL2 that production has never heard of."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
