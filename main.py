#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Dev Horror Story.
Prints satu kalimat cerita horor developer, maks 200 karakter (satu kalimat, tanpa singkatan bertitik).
"""
import os
import sys

LINE = "On Friday at six in the evening I deployed straight to production, the migration dropped the users table, and the only backup was a screenshot of the schema from March."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
