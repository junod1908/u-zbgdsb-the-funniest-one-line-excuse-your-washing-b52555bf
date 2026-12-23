"""Something to Scream Into — one-line washing machine excuse.

The machine confesses: a face mask washed in with the towels drove
it to eat one sock, just to have something to scream into.
Writes the entry line to /output/entry.txt (falling back to ./output
when /output is not writable, for local testing).
"""

import os

LINE = (
    "You washed a face mask in with the towels, so I ate one sock: "
    "I needed something to scream into."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"{len(LINE)}/160 characters")


if __name__ == "__main__":
    main()
