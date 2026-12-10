"""One Sentence to Grow AgentQuest (rebuild round 2).

Writes one sentence to /output/entry.txt: the idea that every daily
check-in earns a badge credit, and three credits mint any badge the user
chooses, so the choice pulls them back daily.
"""

import os

SENTENCE = "Give every daily check-in one badge credit, and let three credits mint any badge the user chooses, so each check-in is a step toward a badge they actually want and the choice pulls them back daily."


def main():
    # Gate guards: the entry must be 1-240 UTF-8 characters, not only
    # whitespace, and a single sentence. Fail loudly instead of writing
    # an invalid entry.
    assert isinstance(SENTENCE, str), "sentence must be text"
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    assert SENTENCE.count(".") == 1, "entry must be a single sentence"
    SENTENCE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Verify what was written matches the constant byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == SENTENCE, "written entry differs from sentence"


if __name__ == "__main__":
    main()
