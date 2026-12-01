# SPDX-License-Identifier: MIT
"""One-Line Language Roast: a single YAML roast, written to /output/entry.txt."""

import os

ROAST = "YAML turned indentation into a load-bearing wall, so one extra space redecorates your entire infrastructure by accident."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ROAST)


if __name__ == "__main__":
    main()
