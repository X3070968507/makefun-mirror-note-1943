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

Post-run review (v1)
--------------------
After running the 78-character version and reading it back as the
finder would, two things felt slightly flat. First, "spit on this
mirror" understates the scene: anyone who has shared a bathroom
knows it is never one polite speck, it is a constellation, and
"all over" paints that exaggeration in two words. Second, the
spoken voice wanted one small intensifier before the punchline,
the way a real partner would actually say it. Alternatives weighed
at this stage:

- "Morning, love. The toothpaste spit all over this mirror is
  testing the 'love' part." (83 chars) — dropping "Your" loses
  the affectionate accusation, which is half the joke.
- "Morning, love. Your toothpaste spit on this mirror is really
  testing the 'love' part." (85 chars) — "really" alone helps the
  voice but leaves the visual gag understated.
- "Morning, love. Your toothpaste spit on this mirror is testing
  the 'love' part — hard." (85 chars) — the trailing tag delays
  the quoted callback and reads written, not spoken.

V1 therefore combined both fixes: "all over" for the picture and
"really" for the voice (91 chars), to be judged on the next run.

Post-run review (v2, final)
---------------------------
The v1 run printed 91 characters and confirmed a single line, but
reading it aloud showed the two intensifiers competing: "all
over" already does the exaggerating, so "really" only postpones
the quoted 'love' callback by a beat. Cutting "really" restores
the snap while keeping v1's better picture.

Final line (84 characters, measured on the verifying run):
"Morning, love. Your toothpaste spit all over this mirror is
testing the 'love' part."

It keeps the warm greeting, the affectionate "Your" accusation,
and the mirror-specific evidence the finder is looking at, and it
ends on the callback with nothing after it to dilute the joke.
"""

import os

LINE = "Morning, love. Your toothpaste spit all over this mirror is testing the 'love' part."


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
