"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = "Works on my machine — mine still has DEBUG=true, a 2019 timezone, and a secret env var called FINAL2 that production has never even heard of."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
