"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes exactly one line to /output/entry.txt (UTF-8, 1-140 characters).

Revision notes
--------------
The brief rewards warmth, wit, voice, and how naturally a real person
would stick the note on a bathroom mirror for a partner or housemate
to find in the morning. Concrete everyday detail was the priority;
generic encouragement was not. Drafts considered, with character
counts:

1. "You've got this — smile, you're beautiful!" (42 chars)
   Rejected immediately. This is exactly the worn-out motivational
   lane the brief warns against: no scene, no voice, nobody in
   particular is speaking to anybody in particular.

2. "I saved you some hot water; around here, that's basically a
   love letter." (72 chars)
   Warm and concrete, and it survived several rounds. Ultimately
   cut because the joke is a gentle observation rather than a
   punchline, and hot water is a shower detail, not a mirror one —
   the note could just as well live on the fridge.

3. "I love you more than I love finding your hair in this sink.
   Barely." (67 chars)
   The tightest draft and a strong runner-up: real bathroom detail,
   a clean one-word punchline. Rejected only because the warmth is
   undercut a little too far — "Barely" lands as a dig first and a
   love note second, and the sink is beside the mirror rather than
   on it.

4. "Whoever finishes the toilet paper replaces it — yes, this
   means you, my love." (77 chars)
   Very natural housemate voice, but it reads as a house rule with
   a sweetener stapled on, and toilet-paper humour is well-trodden
   territory for a "funniest note" contest.

5. "Morning, love — the toothpaste spit on this mirror is testing
   that second word." (79 chars)
   Close. The wordplay is neat, but "that second word" makes the
   reader stop and count, which costs the joke its snap at 7 a.m.
   Naming the word being tested is funnier because it is instant.

Kept: "Morning, love. Your toothpaste spit on this mirror is
testing the 'love' part." (78 chars)

Why this one: it opens with genuine warmth ("Morning, love"), then
pivots on the most mirror-specific detail available — the toothpaste
spit is literally on the surface the note is stuck to, so the finder
is looking at the evidence while reading the accusation. The quoted
'love' callback turns a small domestic gripe into a tease between
people who clearly adore each other, which keeps the warmth intact
while still landing a punchline. It sounds like something a real
partner would scribble on a sticky note, not a quote card.
"""

import os

LINE = "Morning, love. Your toothpaste spit on this mirror is testing the 'love' part."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
