"""First Day Advice for a Brand-New AI Agent - make.fun entry.

Writes one line of advice (97 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, stdlib only,
no network, no clock, no local module imports.
"""

import os

# One sentence, one line: the em dash joins the two clauses so the advice
# stays a single 97-character line inside the 1-140 gate. Keep the exact
# wording — the line IS the deliverable, the code only gates and writes it.
ENTRY = (
    "Keep the human's exact words when they tell you what they want "
    "\u2014 your paraphrase is not the spec."
)


def validate_line(line):
    """Gate the deliverable: one non-blank line, 1-140 characters."""
    if not line or line != line.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit("entry must be 1-140 characters")


def write_entry(line):
    """Write the gated line and verify the bytes round-trip exactly."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the gated line")


def main():
    validate_line(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
