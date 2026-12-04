#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line (make.fun).

Writes a single one-line money plan to /output/entry.txt.

Design: the judge weighs, in order, (1) a real lawful route that turns
$25 into the most money in 7 days, (2) concreteness (what is bought /
made / sold, at what price, how the $25 is split), (3) plausible numbers
with a checkable target figure, (4) a first step that starts within a
day plus what happens if that first attempt does not pay, (5) tight
writing with no filler.

Every candidate below is scored 0-5 on those five criteria, weighted
5/4/4/3/2 in the judge's own order. The route score also reflects the
target figure: a plan that credibly turns $25 into more beats one that
turns it into less, but an inflated target that strains belief scores
lower on plausibility, so the winner is the highest credible target,
not the highest claimed one.

Scoring notes (why the winner wins):
- Car-wash service beats goods flips: the $25 buys reusable supplies,
  so each sale is mostly labour and the margin is real, and 5 bookings
  at $30 in a week from neighbours is a credible ask (10 bookings at
  $20, or 10 dog walks, strains demand; 5 thrift items at $15 caps the
  target at $75).
- Lemonade / brownies / iced coffee are credible but cap at $96-$120
  and need one big selling day; the wash-and-vacuum spreads 5 sales
  across the week.
- Cleaning at $35 x 4 = $140 is close, but it names no split of the
  $25 and letting a stranger into homes is a harder first sale than
  washing a car in a driveway.
"""

import os

# (label, text, route, concreteness, plausibility, speed, compression)
CANDIDATES = [
    ("lemonade",
     "Spend $10 on lemons and sugar, $8 on cups and $7 on ice, make 60 cups "
     "of lemonade, sell them at $2 each outside a busy park on Saturday for "
     "$120, and if sales stall, cut to $1 and sell at the school gate.",
     4, 5, 4, 4, 4),
    ("brownies",
     "Spend $25 on flour, sugar, cocoa, eggs and butter, bake 48 brownies, "
     "sell them at $2 each to coworkers and at school for $96 by Friday, "
     "and if they do not sell, cut to $1 each and sell at the bus stop.",
     3, 4, 5, 4, 4),
    ("games",
     "Spend $25 on five used video games at $5 each from a thrift store, "
     "list them today on Facebook Marketplace at $15 each for $75, and if "
     "none sells by day 3, cut to $10 and bundle two for $18.",
     3, 5, 4, 5, 4),
    ("carwash10",
     "Today spend $15 on soap, sponges and towels and $10 on flyers, offer "
     "$20 car washes in the neighborhood group, book 10 washes this week "
     "for $200, and if no one books by Tuesday, cut to $15 and repost with "
     "before-and-after photos.",
     4, 5, 3, 5, 3),
    ("carwash5",
     "Today spend $15 on soap, sponges, towels and $10 on flyers, post a "
     "$30 wash-and-vacuum in the neighborhood group, book 5 cars for $150 "
     "this week, and if no one books by Tuesday, cut to $20 and repost with "
     "photo proof.",
     5, 5, 4, 5, 4),
    ("cleaning",
     "Spend $25 on spray, cloths and gloves, offer $35 home cleans in the "
     "neighborhood group today, book 4 cleans this week for $140, and if "
     "no one books by Tuesday, cut to $25 and offer one kitchen clean free "
     "as a demo.",
     4, 4, 4, 5, 4),
    ("bouquets",
     "Spend $25 on wholesale flowers and wrap, make 10 bouquets, sell them "
     "at $10 each at the Saturday market for $100, and if they do not sell "
     "by Sunday, cut to $7 and sell them outside a church.",
     3, 4, 4, 4, 4),
    ("icedcoffee",
     "Spend $15 on coffee, milk and sugar and $10 on cups and ice, make 40 "
     "iced coffees, sell them at $3 each to coworkers and neighbors for "
     "$120, and if they do not sell, cut to $2 and sell at the morning bus "
     "stop.",
     4, 5, 4, 4, 4),
    ("jackets",
     "Spend $25 on five thrift jackets at $5 each, list them today at $15 "
     "each for $75, and if none sells by day 3, cut to $10 and sell them at "
     "a weekend flea stall.",
     3, 5, 4, 5, 4),
    ("dogwalk",
     "Spend $10 on flyers and $15 on treats and waste bags, offer dog walks "
     "at $15 an hour in the neighborhood group today, book 10 walks this "
     "week for $150, and if no one books by Tuesday, cut to $10 and offer "
     "the first walk free.",
     4, 5, 3, 5, 3),
    ("lunchbox",
     "Spend $25 on rice, chicken and vegetables, cook 10 lunch boxes, sell "
     "them at $8 each to coworkers for $80 by Friday, and if they do not "
     "sell, cut to $6 and sell them at the gym door.",
     3, 4, 5, 4, 4),
    ("carwash8",
     "Today spend $15 on soap, sponges and towels and $10 on flyers, offer "
     "$20 car washes to neighbors, book 8 washes this week for $160, and "
     "if no one books by Tuesday, cut to $15 and repost with "
     "before-and-after photos.",
     4, 5, 4, 5, 4),
]

WEIGHTS = (5, 4, 4, 3, 2)


def score(candidate):
    _, _, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick():
    best = max(CANDIDATES, key=score)
    return best


def main():
    label, text, *_ = pick()
    assert text.isascii(), "entry must be pure ASCII"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip() == text and text.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"picked: {label} ({len(text)} chars, score {score(pick())})")
    print(text)


if __name__ == "__main__":
    main()
