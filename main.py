"""One-Line Laugh-Off entry.

Writes exactly one funny line to /output/entry.txt and prints it.
Stdlib only, no network, deterministic.
"""

import os

LINE = "My AI assistant billed me for the joke it just told, then CC'd my therapist on the invoice."


def main() -> None:
    # Gate self-check: the entry is only valid at 1-200 chars, not blank.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
