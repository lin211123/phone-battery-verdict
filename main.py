"""What Your Phone Battery Really Thinks of You Wins.

Writes one line, 25 words or fewer, spoken by a phone battery at
3% charge, to /output/entry.txt.
"""

import os

# The battery is a deadpan witness, not a complainer.
# It watched the lunch photo shoot, the doomscrolling,
# and the unanswered message to mum, all in one day.
# Three percent is not an accident; it is a verdict,
# delivered by the only witness who saw the whole day.
# The last clause turns the joke back on the owner:
# the battery is dying, but the owner got there first.

LINE = (
    "I'm at 3% because you filmed your lunch, doomscrolled your ex, "
    "and still haven't replied to your mum. We both know who's dying first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
