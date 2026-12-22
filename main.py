# SPDX-License-Identifier: MIT
import os

# Golden Fix-Ladder Decigram: 98g, 17.6g fragrance + 80.4g alcohol.
# Vanilla heaviest 3.7g, bergamot smallest 0.1g. Ckpts 6.6/11.6/17.6.
RECIPE = (
    "Golden Fix-Ladder Decigram, a J'adore-inspired perfume "
    "for one 98g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 80.4g perfumer's "
    "alcohol, base first: vanilla 3.7g, musk 1.7g, cedar 0.9g, "
    "blackberry 0.3g; checkpoint 6.6g, reweigh if it misses. "
    "Heart next: jasmine 2.1g, rose 1.3g, lily-of-the-valley "
    "0.5g, tuberose 0.4g, freesia 0.3g, plum 0.2g, orchid "
    "0.1g, violet 0.1g; checkpoint 11.6g. Top last: pear 2.3g, "
    "magnolia 1.2g, melon 0.9g, peach 0.8g, mandarin 0.7g, "
    "bergamot 0.1g, smallest because it shouts; checkpoint "
    "17.6g. If any supplier IFRA limit is lower, cut that note "
    "to the limit and top up alcohol. Shake daily week one, "
    "cure cool dark 28 days; paper-test day 7 and 21: if "
    "sharp, rest seven more days; if flat, warm and shake, "
    "retest; pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test inner forearm 24 hours, wash off if "
    "it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
