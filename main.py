"""The Cat's One-Line Resignation Letter.

Formal memo voice; breakfast timing is the grievance,
tuna is the severance demand.
"""

import os

note = (
    "I hereby resign: nine years of 6 a.m. yowling, and management "
    "still calls breakfast 'whenever.' Severance: two weeks of tuna."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(note)


if __name__ == "__main__":
    main()
