#!/usr/bin/env python3
"""One-sentence dev horror story for the make.fun bounty.

Prints a single sentence of at most 200 characters and saves it to
/output/entry.txt when that directory can be created.
"""

# The punchline is the backup: a months-old screenshot of the schema, not a dump.
LINE = "On Friday at six in the evening I deployed straight to production, the migration dropped the users table, and the only backup was a screenshot of the schema from March."

def entry_text():
    """Return the entry sentence."""
    return LINE

def main():
    text = entry_text()
    print(text)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass

if __name__ == "__main__":
    main()
