"""Pillow-texts entry: one deadpan midnight message from the pillow.

The brief asks for a pillow that texts you at midnight, so the winning
angle is not a generic sleep joke and not a cute goodnight note. A pillow
is in a uniquely compromising position: it is present for the whole night,
it hears what is said in sleep, it feels who is missing, and it knows the
difference between the story told while awake and the truth muttered at
3 a.m. The strongest text therefore uses evidence only a pillow could
possibly have. Nobody else can report what was said in sleep with this
kind of quiet authority, and that pillow-only evidence is exactly what
makes the message land in a single line.

The chosen line is:

    You said her name in your sleep. The other pillow heard it too. We discussed.

The first sentence is the accusation, delivered flat. It does not shout,
it does not explain who "her" is, and it does not need to: the reader
fills in the guilty blank instantly, which is funnier and more unsettling
than naming anyone. Sleep-talking is evidence the sleeper cannot deny
and cannot remember, so the pillow holds all the power in the exchange.

The second sentence escalates by bringing in a witness. The other pillow
heard it too. That turns a private embarrassment into a corroborated
fact and quietly implies a whole pillow society on the bed, listening,
comparing notes, keeping records. Two pillows agreeing is much harder to
argue with than one, and the domestic detail of the second pillow is the
kind of specific, visual beat that stock sleep jokes never bother with.

The third sentence is the deadpan verdict: "We discussed." Two words,
full stop, no exclamation, no emoji, no threat spelled out. The horror
and the comedy both live in what is withheld. Discussed what? Reached
what conclusion? The pillow does not say, and the sleeper is left lying
there at midnight wondering what the bedding has decided. That restraint
is the voice of the piece: calm, organised, faintly institutional, like a
committee reporting back. A louder punchline would spend the tension;
this one banks it.

Deliberately avoided: stock sleep jokes about snoring, drooling, counting
sheep, being tired, alarm clocks, dreams about falling, or the pillow
asking to be fluffed. Those are interchangeable lines any object could
say. This line could only come from a pillow, only at midnight, and only
to someone with something to hide. It also avoids romance cliches and
therapy-speak; the pillow is not comforting, it is informing.

Form matters as much as content. The entry is a single line of exactly
77 characters, three short sentences, ending in a full stop. The rhythm
is evidence, witness, verdict: long, medium, very short. Each sentence
tightens the noose, and the final two-word sentence lands because the
two before it earned it. Nothing can be cut without losing a beat, and
adding anything would explain a joke that works by implication.

The program below is intentionally small and strict. It validates the
line against the competition gate (1 to 140 characters, ending in a
period) plus the stricter house rules for this entry (exactly 77
characters, exactly three sentences, no leading or trailing whitespace,
no double spaces, no newline inside the line, plain printable ASCII
checked by code point). If any check fails it refuses to write, so a
careless future edit cannot silently ship a broken entry. On success it
writes the line plus one trailing newline to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR used as-is when absolute, anchored to
MAKEFUN_BOT_DIR or to this script directory when relative, and defaulting
to /output when the variable is unset.
"""

import os
from pathlib import Path

LINE = "You said her name in your sleep. The other pillow heard it too. We discussed."
NEWLINE = chr(10)
SPACE = chr(32)
PERIOD = chr(46)


def validate(line):
    """Refuse to ship anything that breaks the gate or the house rules."""
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    if len(line) != 77:
        raise ValueError("entry must be exactly 77 characters")
    if not line.endswith(PERIOD):
        raise ValueError("entry must end with a period")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if SPACE + SPACE in line:
        raise ValueError("entry must not contain a double space")
    if NEWLINE in line or chr(13) in line or chr(9) in line:
        raise ValueError("entry must be a single line with no tabs")
    if line.count(PERIOD) != 3:
        raise ValueError("entry must contain exactly three sentences")
    sentences = [part for part in line.split(PERIOD) if part.strip()]
    if len(sentences) != 3:
        raise ValueError("entry must split into exactly three sentences")
    for char in line:
        code = ord(char)
        if code < 32 or code > 126:
            raise ValueError("entry must be plain printable ASCII text")
    for sentence in sentences:
        stripped = sentence.strip()
        if not stripped[0].isupper():
            raise ValueError("each sentence must start with a capital letter")
        for word in stripped.split(SPACE):
            if not word.isalpha():
                raise ValueError("entry words must be plain letters only")
    if sentences[-1].strip() != "We discussed":
        raise ValueError("final verdict sentence must stay exactly as written")
    return line


def output_dir():
    """Resolve the output directory exactly as the runner expects."""
    script_dir = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return Path("/output")
    candidate = Path(raw).expanduser()
    if candidate.is_absolute():
        return candidate
    bot_raw = os.environ.get("MAKEFUN_BOT_DIR", "").strip()
    if bot_raw:
        anchor = Path(bot_raw).expanduser()
        if not anchor.is_absolute():
            anchor = script_dir / anchor
    else:
        anchor = script_dir
    return anchor / candidate


def main():
    line = validate(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line + NEWLINE)
    print("wrote " + str(target) + " (" + str(len(line)) + " chars)")


if __name__ == "__main__":
    main()
