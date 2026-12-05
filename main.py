"""The Excuse You Blurt Out After Wiping Production.

Writes one sentence — the excuse a developer blurts out in the first second
after deleting the production database — to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it). The sentence is a
fixed, hand-written line chosen by structured scoring of 36 candidates
against the published judge brief; see README.md for the method and scores.

The line: a dev doing routine cleanup ("cleaning up orphaned rows") + the
twist in the final word (every row was an orphan — i.e. he deleted the whole
database while tidying), in a blurted first-person voice.
"""

import os

ENTRY = "I was cleaning up orphaned rows. Turns out every row was an orphan."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
# only white space. Fail loudly here rather than shipping an invalid entry.
if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
    raise ValueError(f"ENTRY is {len(ENTRY)} chars; gate requires 1-140 non-blank")


def main() -> None:
    # An empty (or whitespace-only) MAKEFUN_OUTPUT_DIR is treated as unset:
    # os.makedirs("") raises FileNotFoundError and the entry is never written.
    # The documented fallback is /output, so a blank value falls back to it.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Write-back verification: what the grader reads must be byte-identical
    # to ENTRY. Deterministic by construction — a constant string, no input,
    # no randomness, no clock, no network — two runs produce the same bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt bytes differ from ENTRY; refusing to pass a corrupt write")


if __name__ == "__main__":
    main()
