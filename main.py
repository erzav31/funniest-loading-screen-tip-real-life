#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip -- a single second-person sentence of at
most 25 words about surviving everyday adult life -- to /output/entry.txt.

The tip: your phone is at 3% again, and the loading screen congratulates
you for unlocking the panic chapter of your day. One numbered detail (3%),
one clean turn (a dead battery framed as an achievement unlocked), short
enough to quote, second person throughout. Verified: 17 words, 95
characters, one sentence, deterministic across runs.
"""

import os

TIP = "Your phone is at 3% again, so congratulations: you have unlocked the panic chapter of your day."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
