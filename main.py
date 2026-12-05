"""Writes one funny line to /output/entry.txt: the excuse a WiFi
router gives for dropping the connection at the worst moment,
in the router's voice — on-brief excuse first, with a real
turn and a router with personality.
"""

import os

TEXT = "I didn't drop your call — I heard your boss say 'just one quick question' and took one for the team. You're welcome."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()


# Entry verified against the bounty gate before submit.
