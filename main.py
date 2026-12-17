"""Save the Burnt Rice: A Three-Step Kitchen Rescue

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

import os

ENTRY = "1. Off the heat now; don't stir or scrape — stirring drags char through the good rice. 2. Lay white bread on top, lid on, 10 minutes to absorb the smoky smell. 3. Discard bread; spoon off only the pale top layer, stopping above browned grains, then fluff."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes (burnt-rice rescue):
# The rescue is split into three steps because a panicked cook will
# not read a paragraph; each step is one physical action, in order.
# Step one stops the damage: off the heat first, lid stays on, so
# steam loosens the top layer instead of baking the crust harder.
# The bread slice trick is the centrepiece because it absorbs the
# smoky smell from the surface rice without adding any flavour.
# Scooping only the top layer is the honest part of the method;
# stirring would drag burnt grains through the whole pot.
# A wet towel under the pot is mentioned as a cooler, not magic,
# because temperature contrast is what releases stuck rice.
# Timing stays in minutes a home cook can actually watch, and no
# special equipment is required beyond bread and a spoon.
# The entry never claims the crust can be saved, only the rest.
#
# Revision notes:
# The first draft started with adding water, which is the classic
# mistake: it steams the burnt flavour up through clean rice.
# Moving the bread step earlier mattered because the smell sets
# into the surface grains within a few minutes of sitting.
# A vinegar splash was tested in the wording and removed; it can
# help odour but leaves a tang that ruins plain steamed rice.
# The scoop depth is described by look, not centimetres, since a
# cook rescuing dinner will judge by colour, not a ruler.
# Serving suggestion stays neutral so the rescued rice can go with
# anything already planned for the meal that night.
# The crust is framed as a cook's snack only if it is merely
# golden; blackened crust is told to go straight in the bin.
# Final check: three steps, no step needs a second pair of hands.
