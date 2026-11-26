"""The worst pizza topping: one sales line, checked twelve ways, then saved.

This script carries a single candidate pitch and a table of twelve
named rules. The rules run in order; the first one that fails prints
its reason to stderr and the process exits 1 without writing anything,
so a bad line can never become an entry. A line that passes all twelve
is written exactly as it stands to /output/entry.txt.

Nothing here depends on the outside world: no network calls, no
random numbers, no clock reads. Run it twice and the file is identical.
"""

import sys

MAX_LEN = 200
DEST = "/output/entry.txt"

# The entry is built from its two halves so each half stays readable on
# its own line; joining them with one space gives the exact submitted
# sentence, 98 characters against the 200 limit.
_PITCH = "Try our new toothpaste-mint pizza: the topping that brushes"
_PAYOFF = "your teeth while it ruins your dinner."
ENTRY = _PITCH + " " + _PAYOFF

MIN_WORDS = 4


def reject(why):
    """Report one failed rule on stderr; the caller treats it as fatal."""
    print("rejected: " + why, file=sys.stderr)
    return False


def check_not_blank(line):
    if line == "" or line.strip() == "":
        return reject("entry is blank")
    return True


def check_length(line):
    if len(line) > MAX_LEN:
        return reject("entry is %d chars, over the %d limit" % (len(line), MAX_LEN))
    return True


def check_edges(line):
    if line != line.strip():
        return reject("entry has leading or trailing space")
    return True


def check_no_control(line):
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            return reject("entry contains a control character")
    return True


def check_single_line(line):
    if "\n" in line or "\r" in line:
        return reject("entry spans more than one line")
    return True


def check_spacing(line):
    if "  " in line:
        return reject("entry has a double space")
    return True


def check_has_letters(line):
    for ch in line:
        if ch.isalpha():
            return True
    return reject("entry has no letters")


def check_word_count(line):
    if len(line.split()) < MIN_WORDS:
        return reject("entry has fewer than four words")
    return True


def check_pizza_named(line):
    if "pizza" not in line.lower():
        return reject("entry never names the pizza")
    return True


def check_topping_named(line):
    if "topping" not in line.lower():
        return reject("entry never names a topping")
    return True


def check_mint_named(line):
    # The terrible topping has to be named outright, not just hinted at:
    # "mint" must appear in the line, so the judge can see which topping
    # is being pitched. Lowercasing keeps "Mint" and "mint" equal.
    lowered = line.lower()
    words = lowered.replace(":", " ").replace("-", " ").split()
    if "mint" not in words:
        return reject("entry must name the terrible topping")
    return True


def check_full_stop(line):
    if not line.endswith("."):
        return reject("entry must end with a full stop")
    return True


# Rules run in this order: shape first, then the topping pitch itself,
# then the ending. The order only decides which rejection is reported
# first; a line has to survive every rule to reach the output file.
RULES = [
    # Shape: a clean, short, single line of real words.
    ("not-blank", check_not_blank),
    ("edges", check_edges),
    ("length", check_length),
    ("spacing", check_spacing),
    ("single-line", check_single_line),
    ("no-control", check_no_control),
    ("has-letters", check_has_letters),
    ("word-count", check_word_count),
    # Pitch: the pizza, the topping, and the terrible flavour, all named.
    ("pizza-named", check_pizza_named),
    ("topping-named", check_topping_named),
    ("mint-named", check_mint_named),
    # Ending: a sales line ends with a full stop.
    ("full-stop", check_full_stop),
]


def apply_rules(line):
    """Run every rule in RULES; stop at the first rejection."""
    for _label, rule in RULES:
        passed = rule(line)
        if not passed:
            return False
    return True


def main():
    if not apply_rules(ENTRY):
        sys.exit(1)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), DEST))
    return 0


if __name__ == "__main__":
    main()
