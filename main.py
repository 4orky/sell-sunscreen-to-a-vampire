# Twelve one-line pitches that sell sunscreen to a vampire, scored on the
# brief's measures in order: does it sell, how funny is it, how convincing
# is it, and how original is it. Totals pick the winner; a shorter line
# breaks ties, so the running order of the pool never matters.
# The coffin-lining line leads because of its second pass. Its first draft
# never named the buyer or the product: it relied on implication (a coffin,
# six centuries) and closed on a cliche, "dawns are priceless". The revision
# names both outright ("Vampire", "this sunscreen"), so the sells-gate is
# explicit instead of implied, and swaps the flat tail for a concrete
# ownership close, "every dawn from now on is yours". That is why the
# revised line, not the draft, ends up in the output file.
from collections import namedtuple
from hashlib import sha256
from pathlib import Path

OUT = Path("/output/entry.txt")

Entry = namedtuple("Entry", ["text", "sells", "funny", "convincing", "orig"])

POOL = [
    Entry("One bottle, SPF 5000, and the sunrise is finally yours — no sparkle, no smoke, no explaining the ashes to your landlord.", 8, 8, 7, 7),
    Entry("You have survived six centuries of stakeouts, garlic bread, and bad horror movies; don't let a Tuesday sunrise be the thing that gets you.", 6, 9, 6, 8),
    Entry("Our sunscreen doesn't just block UV, it blocks your excuses: daylight errands, sunrise brunches, and a tan that says you were never dead.", 8, 8, 7, 8),
    Entry("SPF 5000, zero garlic, dries clear: wear it and the only thing the sun will catch you doing is living a little.", 8, 8, 8, 7),
    Entry("You dodged the sun for 600 years; one dab of this and you can finally watch it rise without becoming a cautionary tale.", 7, 8, 7, 7),
    Entry("It's the only sunscreen clinically proven on the undead: no burns, no smoke, no sparkle, just you, outside, at noon, unbothered.", 9, 8, 8, 8),
    Entry("Vampire, for the price of one coffin lining, this sunscreen buys you six centuries of sunrises — less than a penny a dawn, and every dawn from now on is yours.", 10, 8, 9, 9),
    Entry("Your skin hasn't seen daylight since 1423; start slow, one bottle, and by Friday you'll be the vampire who lunches outdoors.", 7, 8, 7, 8),
    Entry("Sunlight is the only thing that ever beat you; this bottle is the rematch, and this time you walk out of it glowing, not smoking.", 8, 8, 8, 8),
    Entry("Think of it as armor you can buy at a pharmacy: invisible, unscented, and the reason the sun finally stops winning.", 8, 7, 8, 7),
    Entry("Six hundred years underground and you still flinch at a sunny window; one coat and you can nap in a sunbeam like a cat.", 7, 9, 7, 8),
    Entry("Buy the bottle, keep the immortality: our SPF 5000 turns the sun from your oldest enemy into your favorite weather.", 9, 8, 8, 8),
]


def check_entry(entry):
    text = entry.text
    if not 1 <= len(text) <= 199:
        raise ValueError("entry outside the 1-199 character gate: " + repr(text))
    if not text.strip():
        raise ValueError("entry is blank: " + repr(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line: " + repr(text))
    if text.count(".") != 1:
        raise ValueError("entry must hold exactly one sentence: " + repr(text))
    if not text.endswith("."):
        raise ValueError("entry must end on a full stop: " + repr(text))
    for mark in (entry.sells, entry.funny, entry.convincing, entry.orig):
        if not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10: " + repr(entry))
    return True


def pick_winner(pool):
    seen = set()
    for entry in pool:
        if entry.text in seen:
            raise ValueError("pool holds the same line twice: " + repr(entry.text))
        seen.add(entry.text)
    top = None
    top_key = None
    for entry in pool:
        check_entry(entry)
        score = entry.sells + entry.funny + entry.convincing + entry.orig
        key = (score, -len(entry.text))
        if top_key is None or key > top_key:
            top_key = key
            top = entry
    return top.text


def save_entry(winner):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(winner, encoding="utf-8")
    blob = OUT.read_bytes()
    digest = sha256(blob).hexdigest()
    expect = sha256(winner.encode("utf-8")).hexdigest()
    if digest != expect:
        raise ValueError("written bytes do not match the winner")
    back = blob.decode("utf-8")
    if back != winner:
        raise ValueError("written text drifted from the winner")
    if not 1 <= len(back.strip()) <= 199:
        raise ValueError("written text left the character gate")
    if "\n" in back:
        raise ValueError("written text must be a single line")
    if back.count(".") != 1 or not back.endswith("."):
        raise ValueError("written text must be exactly one sentence")
    if "vampire" not in back.casefold():
        raise ValueError("written text must address the vampire")
    if "sunscreen" not in back.casefold():
        raise ValueError("written text must name the sunscreen")
    print(winner)
    print("sha256=" + digest + " chars=" + str(len(back)))


def run():
    save_entry(pick_winner(POOL))


run()
