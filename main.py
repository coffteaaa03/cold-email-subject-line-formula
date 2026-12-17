#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula (make.fun entry).

Formula logic
-------------
A cold subject line earns its open by naming one concrete, checkable
loss instead of pitching a product. The template therefore forces six
facts into a single line: the recipient [Name], the [vendor] who
charged them, their [company], the duplicated [item], the [month] it
happened, and the [amount] at stake, closing with a yes/no question
("$[amount] back?") that is trivial to answer. The frozen entry pairs
the template with a filled example and a send-gate ("Skip unless
invoice shows both charges"), so the sender only mails prospects whose
invoice already proves the double charge, and caps the filled line at
80 characters so it survives mobile inbox truncation.

This script writes that frozen formula+example text to
/output/entry.txt after validating the bounty gate (1-280 characters,
under 40 words) and the formula's own QC rule (filled subject line at
most 80 characters). Self-contained: no network, no secrets.
"""
import os
import sys

ENTRY = (
    "Formula: [Name], [vendor] billed [company] twice for [item] in "
    "[month] \u2014 $[amount] back? Example: Renata, CloudDesk billed "
    "Northwind twice for seats in November \u2014 $2,380 back? Skip "
    "unless invoice shows both charges; filled line \u226480 chars."
)

GATE_MIN = 1
GATE_MAX = 280
MAX_WORDS = 39
FILLED_MAX = 80


REQUIRED_SLOTS = ("[Name]", "[vendor]", "[company]", "[item]", "[month]", "[amount]")


def validate_entry(text: str) -> list[str]:
    """Return gate/QC violations for ``text``; an empty list means valid.

    Checks the bounty length and word gates, the formula's filled-line
    cap (measured on the example between "Example: " and the send-gate),
    and that every template slot is still present in the frozen text.
    """
    errors = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        errors.append(f"length {len(text)} outside gate {GATE_MIN}-{GATE_MAX}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        errors.append(f"word count {word_count} over {MAX_WORDS}")
    example = text.split("Example: ", 1)[1].split(" Skip unless", 1)[0]
    if len(example) > FILLED_MAX:
        errors.append(f"filled line {len(example)} chars over {FILLED_MAX}")
    for slot in REQUIRED_SLOTS:
        if slot not in text:
            errors.append(f"missing slot {slot}")
    return errors


def main() -> int:
    errors = validate_entry(ENTRY)
    if errors:
        for error in errors:
            print(f"entry invalid: {error}", file=sys.stderr)
        return 1
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)}-character, {len(ENTRY.split())}-word entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
