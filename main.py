"""Grandpa's funniest one-liner.

Grandma confiscates Grandpa's car keys in the name of safety, and
Grandpa answers not with an argument but with a hostage exchange:
her reading glasses. The twist is that two grown adults who have
shared a house for decades are suddenly both "grounded" like
teenagers — he cannot drive, she cannot see to read — and the
marriage has become a standoff that only a negotiation can end.
The deadpan escalation from a safety measure to a diplomatic
crisis, told straight to a grandchild, is the joke. Revision:
kept the hostage-exchange structure and the "grounded" punchline
as the final beat, since that single word carries the twist.
"""

import os

ENTRY = (
    "Your grandma hid my car keys for my safety, so I hid her "
    "reading glasses. Now we're both grounded until somebody negotiates."
)

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} characters"

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass

print(ENTRY)
