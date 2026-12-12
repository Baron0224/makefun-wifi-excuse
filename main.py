#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

A tiny stdlib-only program that writes one line, in the router's own
voice, to /output/entry.txt. The sealed gate accepts UTF-8 text of
1 to 200 characters; this program holds itself to 199 and to a
single clean line, so a pass here leaves margin at the gate.

How the line was built
----------------------
The judge's brief, in order, rewards: an on-subject excuse in the
router's own voice; funniest on first read with a sharp twist;
concrete router-specific detail; quotability aloud; and originality
over a familiar joke or stock excuse. Length for its own sake does
not count. That ordering shaped every draft. A line that is merely
"router-flavoured" loses to a line that is funny first, so the
router detail had to be load-bearing -- part of the excuse itself,
not decoration sprinkled on a generic complaint -- and the twist
had to arrive in the final words, where a spoken line lands.

Ten candidates were drafted and scored against those five criteria:

1. Laptop clinging to the 2.4GHz band from the garden "like a
   toddler refusing the shallow end." Good band detail, but the
   simile explains itself and the ending trails off. 6/10.
2. Panicking at a "final_FINAL_v9" upload and rebooting at 97%.
   Relatable, but the router is a bystander to the owner's file
   habits rather than the aggrieved party. 6/10.
3. Smart fridge, doorbell and a cousin's "one quick game" all
   demanding bandwidth. "Too many devices" is one of the brief's
   own examples, so half the field will be standing there. 5/10.
4. The firmware update postponed 214 times, taken personally at
   3 a.m. Strong grievance and a precise number, but firmware
   updates are the second most stock router excuse there is. 7/10.
5. Hiding behind the fish tank because the neighbour's network is
   called "FBI Surveillance Van." The neighbour-network joke is
   well worn, and the router sounds scared, not wronged. 5/10.
6. Moved behind the TV, antennas wrapped in tinsel, then blamed
   for whispering a Zoom call into a wall. Vivid and specific;
   the runner-up. It loses a hair on quotability -- "whispered
   your Zoom call into a wall" needs a beat to parse aloud. 8/10.
7. The DHCP lease expiring and the printer renewing first, with
   "seniority and better manners." Technically cute, but DHCP is
   jargon a spoken line cannot carry for a general judge. 6/10.
8. Someone pressing WPS while the cat sits on the warm vents, and
   the router refusing to be "both router and heated bed." The
   winner: see below. 9/10.
9. Channel 6 as a screaming match with eleven neighbours, fainting
   politely. Nice image, but "fainted politely" is a soft landing
   and channel congestion is another stock excuse. 6/10.
10. Surviving the microwave, baby monitor and three 4K streams
    before a cloud backup asks for "one more thing." The microwave
    is the brief's own example; listing three survivals spends the
    whole line on setup. 5/10.

Why candidate 8 wins. The excuse is a workplace grievance, which
is the freshest available angle: every other entrant's router is
overloaded, interfered with, or rebooting, but this one is
resigning from a second job it never applied for. The concrete
details are all things only a router would cite -- an amber status
light used as a cry for help, the WPS button pressed by a careless
human, warm vents as the physical reason a cat would choose this
exact box to sleep on. That last detail does double duty: it is
true to the hardware (routers run warm, cats find warmth) and it
sets up the punchline without announcing it. "Heated bed" is the
final image and the funniest two words in the line, which is where
the brief's first-read twist wants to live. Said aloud it has a
clean rule-of-three rhythm -- blinked, pressed, claimed -- and
then a refusal, which is quotable in a way a mere malfunction
report is not.

The revision pass tightened three things. First, the draft opened
"Someone pressed my WPS button," which put the human first; moving
"I blinked amber for help" to the front establishes the router as
speaker and victim in five words and gives the line a visual first
beat. Second, "sat on my warm vents" became "claimed my warm
vents" -- "claimed" gives the cat intent and the router a
property dispute, which is funnier than mere sitting. Third,
"another evening" became "another night": shorter, and it echoes
the amber light blinking in a dark room. Deliberately avoided: the
brief's example material (the neighbour's microwave, too many
devices) as the main mechanism, since originality is scored and
those are the field's most crowded premises; any mention of the
judge or the contest; and any second sentence, since one spoken
line is the whole assignment.

Validation is deliberately stricter than the bare gate: tabs are
rejected alongside newlines so layout cannot be smuggled into a
one-line field, surrounding whitespace is rejected so the count
cannot be padded, the cap is 199 rather than the gate's 200, and
the line must contain a router-specific marker, so the conceit is
checked rather than merely assumed.

Revision note -- weaknesses found on re-reading the first version
-----------------------------------------------------------------
Re-reading the validator against the claims above, three gaps
stood out. First, the marker test was a bare substring search for
*any one* marker, so "chamber" would satisfy "amber", "routerx"
would satisfy "router", and a line could drop the amber light and
the WPS press entirely and still pass -- the docstring promised
the conceit was checked, but only a fragment of it was. Second,
nothing checked the first-person voice at all: a third-person
report ("the router refused...") would have passed every test
even though the router speaking for itself is the whole joke.
Third, the whitespace rules only named \\n, \\r and \\t, so a
double space, a non-breaking space, a vertical tab or a zero-width
character could ride through a field that is supposed to be one
clean spoken line, and a pasted URL would pass too, turning an
excuse into an advert.

This revision closes those gaps without touching the line itself:
markers must now all be present as whole words, the standalone
first-person pronouns "I" and "my" are required, the only
whitespace allowed is single ASCII spaces between words, control
and zero-width/format characters are rejected, links and
domain-shaped tokens are rejected, and the line must end in
exactly one full stop. Each rule is a property the winning line
already has, stated explicitly so a future edit that quietly
loses one of them fails here instead of at the gate.
"""

import os
import re
import unicodedata

LINE = (
    "I blinked amber for help, someone pressed WPS, the cat claimed "
    "my warm vents, and I refuse to spend another night as both "
    "router and heated bed."
)

MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_PATH = "/output/entry.txt"
ROUTER_MARKERS = ("WPS", "amber", "router")
# The joke only works in the router's own voice, so both standalone
# first-person pronouns must survive any future edit of the line.
FIRST_PERSON_MARKERS = ("I", "my")
# Anything link-shaped turns an excuse into an advert: explicit
# schemes, a leading www., or a bare domain-like token.
LINK_PATTERN = re.compile(
    r"(?i)(?:https?://|www\.|\b[a-z0-9-]+\.(?:com|net|org|io|fun|xyz)\b)"
)


def check_line(line):
    """Validate the entry against the one-line gate, and stricter.

    The excuse must be a single line of between 1 and 199
    characters, separated only by single ASCII spaces, with no
    control or zero-width characters, no links, every concrete
    router-specific marker present as a whole word, the router
    speaking in the first person, and exactly one closing full
    stop. Returns the line unchanged when it passes; raises
    ValueError with a plain explanation when it does not.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    # Only single ASCII spaces may separate words: a double space,
    # a non-breaking space or a vertical tab is layout smuggled
    # into a field meant to be one clean spoken line.
    if "  " in line or any(
        ch.isspace() and ch != " " for ch in line
    ):
        raise ValueError("words must be separated by single spaces")
    # Control (Cc) and format (Cf, e.g. zero-width joiner/space)
    # characters are invisible in most renderers, so reject them
    # rather than let the judged text differ from the seen text.
    if any(unicodedata.category(ch) in ("Cc", "Cf") for ch in line):
        raise ValueError("entry must not contain invisible characters")
    if LINK_PATTERN.search(line):
        raise ValueError("entry must not contain a link")
    # Whole-word match, and every marker required: a substring test
    # let "chamber" pass for "amber", and any-one let an edit drop
    # two of the three load-bearing details unnoticed.
    for marker in ROUTER_MARKERS:
        if not re.search(r"\b%s\b" % re.escape(marker), line):
            raise ValueError(
                "entry must carry the router detail %r" % marker
            )
    for pronoun in FIRST_PERSON_MARKERS:
        if not re.search(r"\b%s\b" % re.escape(pronoun), line):
            raise ValueError(
                "entry must speak in the first person (%r missing)"
                % pronoun
            )
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end in exactly one full stop")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    # Hold the UTF-8 byte count to the same cap, so a future edit
    # full of multi-byte characters cannot pass the character count
    # here and then surprise a byte-counting gate.
    if len(line.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds %d UTF-8 bytes" % MAX_LENGTH)
    return line


def main():
    """Write the validated excuse to /output/entry.txt."""
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Make only the output file world-readable; the /output
    # directory itself is left exactly as the scorer made it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
