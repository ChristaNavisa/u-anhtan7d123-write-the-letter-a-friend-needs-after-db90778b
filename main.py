#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

The program writes a fixed letter to /output/entry.txt. It takes no input,
makes no network calls, and always writes the same bytes.
"""

import os

LETTER = """Hey,

I know that sick feeling - refreshing the chart, doing the maths again, hoping the numbers change. I've been there. It feels awful, and it doesn't mean you're stupid. It means you cared, and you moved too fast.

Here's the one thing I'd keep: don't try to win it back tonight. That urge, right now, is the real trap - it's how a small loss turns into a big one. Let it sit. Sleep on it.

You haven't lost the ability to make good calls. You just made a rushed one. Take the lesson, keep the rest of your money safe, and we'll talk before the next move.

I'm here."""

def main():
    # The gate allows 1 to 700 UTF-8 characters, not only white space.
    assert 1 <= len(LETTER) <= 700 and LETTER.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
