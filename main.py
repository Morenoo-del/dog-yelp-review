"""A Dog's One-Line Yelp Review — make.fun entry.

Writes a dog's one-line Yelp review to /output/entry.txt.
The review is baked in as a constant: the program runs in a sandbox with
no network, so nothing is fetched at runtime. Standard library only.
"""

import os

# The entry: one line, 200 characters or fewer, in the dog's own voice.
# Stars, service, snacks — and the dog's logic about who cleaned up.
ENTRY = (
    "Four stars: the waiter dropped a steak, the floor was delicious, "
    "and nobody thanked me for cleaning it up before the humans could."
)


def output_path():
    """Return the entry.txt path: MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_entry(text):
    """Enforce the competition gate before writing: 1-200 chars, one line."""
    if not (1 <= len(text) <= 200):
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")


def main():
    check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
