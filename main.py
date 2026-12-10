"""Write the entry line for Your Mom's Most Repeated Line.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 200 characters, not only white space. This program writes one
fixed line, deterministically, with no input and no network.
"""

import os

LINE = (
    "Kalau makan di rumah orang, jangan nambah nasi sebelum "
    "ditawari dua kali—nanti dikira di rumah Ibu nggak pernah masak."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line outside the 1-200 character gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    # Read-back self-check: the file on disk must be byte-identical to
    # the intended line, so a partial or re-encoded write fails loudly
    # here instead of silently changing the judged text.
    with open("/output/entry.txt", "rb") as f:
        if f.read() != payload:
            raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
