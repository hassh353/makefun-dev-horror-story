"""Dev horror story in a single sentence.

This tiny program holds one disastrous Friday-evening story and
prints it. It also saves the same line to /output/entry.txt when
that folder can be created, so the entry can be checked later.
"""

import os

# The one-sentence entry for the bounty. Keep it as a single line.
STORY = (
    "On Friday at six in the evening I deployed straight to production, "
    "the migration dropped the users table, and the only backup was a "
    "screenshot of the schema from March."
)

# Bounty rule: the entry must stay within 200 characters.
MAX_CHARS = 200


def story_length(text):
    """Return how many characters a piece of text contains.

    Kept as its own tiny helper so the length check in main()
    reads like plain English instead of a bare len() call.
    """
    return len(text)


def main():
    """Print the story, after making sure it fits the limit."""
    size = story_length(STORY)
    if size > MAX_CHARS:
        raise ValueError(
            f"Story is {size} characters, over the {MAX_CHARS} limit."
        )
    print(STORY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(STORY + "\n")
    except OSError:
        # Saving a copy is a bonus, not the point of the program,
        # so a missing /output folder should not stop the print.
        pass


if __name__ == "__main__":
    main()
