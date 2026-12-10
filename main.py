"""Entry program for "Your Mom's Most Repeated Line".

Writes one fixed line to /output/entry.txt. The competition gate
accepts UTF-8 text of 1 to 200 characters that is not only white
space; this program checks its own line against that gate before
writing, so a bad edit fails here instead of at grading.

The line won an internal duel against the previous entry and eleven
other candidates: a direct address, one counted grievance, and the
punch kept for the final clause.
"""

import os

LINE = (
    "Jangan taruh gelas kosong di kulkas lagi, Nak—Ibu sudah tiga "
    "kali membukanya penuh harapan, isinya cuma hawa dingin."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line is outside the 1-200 character gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-empty line")
    os.makedirs("/output", exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        if handle.read() != payload:
            raise SystemExit("written entry does not match the line")


if __name__ == "__main__":
    main()
