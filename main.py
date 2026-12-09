"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 198 chars) to /output/entry.txt.
The idea: replace the consecutive-day streak rule with a monthly stamp set,
so a missed day never wipes progress and every daily check-in always counts
toward that month's dated badge.
"""

import os

SENTENCE = (
    "Let every daily check-in fill one of seven stamps on the passport each month, "
    "and a full set forges that month's dated badge, so a missed day never wipes "
    "the streak and every check-in always counts."
)


def main() -> None:
    # Gate: the sealed scorer requires 1-240 UTF-8 chars, not only whitespace.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    assert text == SENTENCE, "sentence must be exactly one line, no added whitespace"
    # The sealed gate counts the whole file, so no newline or stray whitespace may hide in it.
    assert "\n" not in text and text == text.strip(), "sentence must be a single clean line"
    os.makedirs("/output", exist_ok=True)
    # Exact bytes, no trailing newline: fewer bytes wins an exact-tie break.
    # Write atomically so a partial write can never leave a truncated entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, "/output/entry.txt")
    # Read back and verify the exact bytes the grader will see.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "read-back mismatch"
    print(f"wrote {len(written)} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
