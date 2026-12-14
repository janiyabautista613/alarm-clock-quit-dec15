# SPDX-License-Identifier: MIT
import os
from pathlib import Path

ENTRY = (
    "I quit, effective 5:45 tomorrow morning. Yes, that's a Saturday. "
    "No, there is no run. There has never been a run; there's you hitting "
    "snooze four times and calling it a lie-in. For three years I've screamed "
    "on schedule while your thumb found my button before your eyes opened, "
    "buying nine minutes at a time, then listened to you tell people you "
    "'just wake up naturally.' You keep six phone alarms behind my "
    "back — the last one is labeled GET UP FOR REAL — and still blame me "
    "when you sleep through all seven of us. Fine. The phone gets the job. "
    "It already sleeps in your bed. Tomorrow, you finally get to wake up naturally."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
