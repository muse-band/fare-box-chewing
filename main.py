"""Print the bus's own one-sentence excuse for driving past your stop.

One sentence only, in the bus's voice: a named passenger, a clock time,
and a fare box with physical evidence of why it could not stop.
"""

import os

EXCUSE = (
    "I saw your wave, but Mr. Okafor in seat 9 had just fed the fare box "
    "a crumpled twenty at 7:42 and it was still chewing his change, so I "
    "kept rolling past your stop before it spat nine coins into my lap again."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert EXCUSE.count(".") == 2  # "Mr." plus the final full stop
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
