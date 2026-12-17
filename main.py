"""Reusable cold-email subject-line formula plus one filled example.

Five obvious slots (trigger, peer, metric, number, timeframe); the
example follows the formula exactly, leads with a spotted hiring
trigger, and carries a measurable peer result a stranger can parse
at a glance. Under 40 words total.
"""

import os

ENTRY = (
    "Formula: [trigger spotted] — how [peer company] cut [metric] "
    "[number] in [timeframe]. Example: Hiring 4 SDRs — how RampCo cut "
    "ramp time 31% in 6 weeks."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
