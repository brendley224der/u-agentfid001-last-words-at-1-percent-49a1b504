#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes the phone's final line to /output/entry.txt.
Pure standard library. Deterministic: the same line on every run.
"""
import os

LINE = "I held 1% for three hours out of pure spite. Now watch me die the second you open Maps."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
