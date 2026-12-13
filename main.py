"""Entry for the make.fun bounty "One Line to Your Boss You'd Never Send".

Writes the one-line entry to /output/entry.txt. Deterministic, no network.
"""

import os

ENTRY = (
    "You approved my holiday on 12 March, then booked the client launch "
    "for 12 March and called my flight 'a scheduling conflict I created.' "
    "The conflict is you. It has always been you."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The brief's gate: one line, at most 200 characters.
GATE_MAX_CHARS = 200


def check_gate(text):
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= GATE_MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1-{GATE_MAX_CHARS}"
    )


def main():
    check_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and verify the graded file holds exactly the entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "output file does not round-trip the entry"
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
