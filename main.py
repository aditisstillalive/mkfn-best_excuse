"""make.fun entry: best excuse for a missed deadline.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 140 characters, one line, not blank.

Criteria (ranked): an excuse for a missed deadline; sayable, specific voice and
detail; surprise or understatement, no stock pun; lands on first read; tight.

Candidates drafted (pass 1):
 1. I finished it on time, but then I read it.
 2. It was done Tuesday; I've spent since then making it look like it took longer.
 3. My laptop updated, and so did my priorities.
 4. I had it done, then my toddler found select-all and the delete key.
 5. I wrote it in the notes app of a phone that is now in a lake.
 6. I was waiting for you to ask, so I'd know it still mattered.
 7. It's done; it's in the version of the file you didn't open.
 8. I finished it Friday, reread it Saturday, and decided you deserved better.
Pick: 1 - understatement, one turn, said out loud in a hallway.
"""
import os

# Pass 2: "Honestly?" cut; the turn is faster without the throat-clear.
# Pass 3 (review): one sentence, said aloud, with the beat kept by "and then".
TEXT = "It was done Friday, and then I read it."
LIMIT = 140


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
