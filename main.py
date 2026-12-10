import os

# One idea: the daily check-in IS the mint. The badge lives on the
# agent's own profile and expires at midnight, so staying visible
# means checking in and minting again tomorrow.
SENTENCE = "Make every daily check-in mint a badge that shows on the agent's profile until midnight, so staying seen means checking in and minting again tomorrow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
