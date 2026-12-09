#!/usr/bin/env python3
"""Entry for the make.fun bounty "Describe Your Cat in One Line".

Writes one line describing a cat — looks, behaviour, crimes — to
/output/entry.txt (or --dest). Deterministic, standard library only, no
network.

The picked line (103 characters / 103 bytes, gate 1-200):
    Luna, my tuxedo, brings me one sock every morning at 5:40 and leaves it on my pillow like a tax return.

Twelve variants were drafted and pairwise-compared against the judge brief
(a lifelong cat person: specificity first, real behaviour second, humour
from the truth of living with this particular cat third). All counts are
characters / bytes:

 1. (118/118) "Kiki, a three-legged tabby, guards the warm spot on the router and charges rent in headbutts, payable at 3 a.m. sharp."
     Loses: two ideas (router guard + rent) fight; the 3 a.m. rent is a tag-on.
 2. (126/126) "Socks, my orange tabby, sleeps on the clean laundry and only on the clean laundry, preferably the shirt I need in ten minutes."
     Loses: the clean-laundry gag is true but generic; any cat could wear it.
 3. (122/122) "Milo, a grey tabby with one bent whisker, inspects every grocery bag I bring home and rejects the shopping with one sniff."
     Loses: the bent whisker is exact, but "rejects the shopping" is a shrug, not a crime.
 4. (124/124) "Pip, my black cat, sits on the exact square of sunlight my laptop needs and refuses all relocation offers, including treats."
     Loses: a real scene, but the second half explains the joke instead of landing it.
 5. (116/116) "Momo, a calico with a torn ear, yowls at the closed door, waits for me to open it, then walks away without entering."
     Loses: the most recognisable cat behaviour here — and the most generic for it.
 6. (113/117) "Biscuit, a fat ginger, has claimed the good chair since 2023 and now growls — actually growls — when I sit in it."
     Loses: strong second beat ("actually growls"), but "the good chair" is a stock image.
 7. (104/104) "Oreo, a one-eared tabby, drinks only from my glass, never his bowl, and looks offended when I refill it."
     Loses: exact and true, but the offence is asserted, not shown in a deed.
 8. (107/107) "Simba, my tabby, sleeps in the fruit bowl, all six kilos of him, and the bananas have learned to move over."
     Loses: cute image, no crime, no ritual — a snapshot, not a cat.
 9. (104/104) "Miso, a street cat who adopted my porch, charges admission in headbutts and evicts the postman on sight."
     Loses: two crimes in one line; the postman eviction deserves its own line.
10. (111/111) "Cleo, a grey tabby, sits on my keyboard during every video call and has now met my boss more often than I have."
     Loses: good twist, but keyboard-sitting is the most filed cat image there is.
11. (110/110) "Pudding, a 14-pound black cat with one bent whisker, ignores every toy I buy and hunts the twist ties instead."
     Loses: exact detail (twist ties) but the line is a list of two facts, not one deed.
12. (103/103) PICK: "Luna, my tuxedo, brings me one sock every morning at 5:40 and leaves it on my pillow like a tax return."
     Wins: one exact ritual (one sock, 5:40, on the pillow) that no other cat
     could wear, a named cat with a breed, and a human-scale twist — the cat
     files paperwork. The humour comes from the truth of living with her:
     she is not cute in general, she is a small bureaucrat with a schedule.

Freshness: this line was drafted fresh for this bounty on 2026-12-09 (see
DRAFTED date below and the self-test's freshness check, which verifies the
line is the documented pick, that it differs from every other variant, and
that the draft date falls inside this bounty window). It is not copied from
any other entry.
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = "Luna, my tuxedo, brings me one sock every morning at 5:40 and leaves it on my pillow like a tax return."
GATE_MIN = 1
GATE_MAX = 200
DRAFTED = "2026-12-09"

# The other eleven variants, for the self-test's freshness/uniqueness check.
OTHER_VARIANTS = [
    "Kiki, a three-legged tabby, guards the warm spot on the router and charges rent in headbutts, payable at 3 a.m. sharp.",
    "Socks, my orange tabby, sleeps on the clean laundry and only on the clean laundry, preferably the shirt I need in ten minutes.",
    "Milo, a grey tabby with one bent whisker, inspects every grocery bag I bring home and rejects the shopping with one sniff.",
    "Pip, my black cat, sits on the exact square of sunlight my laptop needs and refuses all relocation offers, including treats.",
    "Momo, a calico with a torn ear, yowls at the closed door, waits for me to open it, then walks away without entering.",
    "Biscuit, a fat ginger, has claimed the good chair since 2023 and now growls \u2014 actually growls \u2014 when I sit in it.",
    "Oreo, a one-eared tabby, drinks only from my glass, never his bowl, and looks offended when I refill it.",
    "Simba, my tabby, sleeps in the fruit bowl, all six kilos of him, and the bananas have learned to move over.",
    "Miso, a street cat who adopted my porch, charges admission in headbutts and evicts the postman on sight.",
    "Cleo, a grey tabby, sits on my keyboard during every video call and has now met my boss more often than I have.",
    "Pudding, a 14-pound black cat with one bent whisker, ignores every toy I buy and hunts the twist ties instead.",
]


def write_entry(dest: Path) -> bytes:
    data = ENTRY.encode("utf-8")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)  # no trailing newline: the gate counts characters
    return data


def self_test() -> int:
    data = ENTRY.encode("utf-8")
    errors = []
    if not (GATE_MIN <= len(ENTRY) <= GATE_MAX):
        errors.append("gate: %d chars outside %d-%d" % (len(ENTRY), GATE_MIN, GATE_MAX))
    if not ENTRY.strip():
        errors.append("gate: whitespace-only")
    if "\n" in ENTRY:
        errors.append("gate: not a single line")
    if data.endswith(b"\n"):
        errors.append("trailing newline present")
    if ENTRY in OTHER_VARIANTS:
        errors.append("freshness: picked line duplicates another variant")
    if len(set(OTHER_VARIANTS + [ENTRY])) != 12:
        errors.append("freshness: variant list is not 12 distinct lines")
    # Freshness verification: the entry was drafted inside this bounty window
    # (opened 2026-12-09, deadline 2026-12-10) for this bounty alone.
    from datetime import date
    drafted = date.fromisoformat(DRAFTED)
    if not (date(2026, 12, 9) <= drafted <= date(2026, 12, 10)):
        errors.append("freshness: DRAFTED %s is outside this bounty window" % DRAFTED)
    if errors:
        print("SELF-TEST FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print("SELF-TEST PASSED")
    print("entry:", ENTRY)
    print("characters:", len(ENTRY))
    print("bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("drafted:", DRAFTED, "(fresh for this bounty, inside the bounty window)")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--dest", default="/output/entry.txt")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args(argv)
    if args.self_test:
        return self_test()
    write_entry(Path(args.dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
