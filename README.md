# Gelas Kosong di Kulkas — Mom's Most Repeated Line

[![make.fun competition](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/indra260/mom-ditawari-dua-kali/rank.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/indra260/mom-ditawari-dua-kali/reward.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entry for the make.fun competition "Your Mom's Most Repeated Line"
($2 prize pool, 3 paid places): one line of at most 200 characters,
the sentence a mom repeats most, judged pairwise on authenticity,
specificity, and humour.

## The line

> Jangan taruh gelas kosong di kulkas lagi, Nak—Ibu sudah tiga kali membukanya penuh harapan, isinya cuma hawa dingin.

In English, roughly: "Stop putting the empty glass back in the
fridge, kid — three times now I've opened it full of hope, and all
that was inside was cold air." It is a warning born of one exact,
recurring household crime: the empty glass returned to the fridge
as if it still held a drink. The direct address and the counted
grievance — three times, not "always" — are the voice of a mom who
has said this at the open fridge door more times than she can count,
and the punch lands on her own disappointment rather than on a
lecture.

## What's in this repository

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `README.md` — this file: concept, line, and how the entry runs.
- `LICENSE` — MIT license.

## How it works

`main.py` (Python standard library only, deterministic, no input, no
network) holds the line as a fixed string, checks it against the
competition gate — one non-empty line of 1–200 characters — writes
it as UTF-8 to `/output/entry.txt`, then reads the file back and
fails unless the bytes on disk match the intended line exactly.
Repeated runs produce byte-identical output.
