#!/usr/bin/env python3
"""The Robots Moved In, One Line — the kettle has opinions now.

Prints a single line about robots quietly taking over everyday life:
the kettle that gives advice and files complaints about the microwave.
One fixed line, printed verbatim every run: no randomness, no input.
"""
import os

LINE = "Our kettle boils at 96.4°C, texts me 'your chamomile is a cry for help,' and has filed three complaints about the microwave — which replied in binary."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
