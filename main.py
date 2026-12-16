"""One funny sentence, chosen from a shortlist drafted for this entry.

Candidates considered:
 1. I joined a gym in January, went twice, and now my membership card
    gets more exercise than I do: it travels in my wallet everywhere.
 2. After 14 years my goldfish learned one trick: pretending not to
    know me whenever guests ask whose it is.
 3. I set six alarms to wake up early and slept through every one;
    my snooze button has a better attendance record than I do.
 4. My houseplant has survived three moves, two droughts and my
    cooking, so at this point it waters me emotionally.
 5. I told my calendar I needed a day off, so it gave me
    February 29th: once every four years, and I still have to work it.
 6. My dentist said I need a crown, so at last I feel like royalty:
    expensive, silent, and drilled by appointment.

The calendar line won: a concrete date, a small sting, and the laugh
arrives in the final clause.
"""

import os

WINNER = (
    "I told my calendar I needed a day off, so it gave me February 29th: "
    "once every four years, and I still have to work it."
)


assert len(WINNER) <= 200, "one-liner gate is 200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(WINNER)


if __name__ == "__main__":
    main()
