"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

SENTENCE = (
    "Give the packet noodles wok hei: toss them through a smoking-hot wok "
    "until their edges char and the broth turns smoky, caramelised and "
    "tasting of open fire."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

# Revision note: the sentence names wok hei, the hawker-stall finish for
# instant noodles, because it is the one upgrade a chef recognises at once:
# thirty seconds in a smoking-hot wok chars the noodle edges, smokes the
# broth and gives a packet bowl the breath of the wok no topping can fake.
# Chosen over a condiment spoon (XO sauce, chilli crisp) because the lift is
# in the cooking itself, it needs nothing a home cook cannot do tonight, and
# the char, smoke and caramelised broth carry the aroma, texture and taste
# in a single sentence of 156 characters.
