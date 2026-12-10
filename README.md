# Ditawari Dua Kali — Mom's Table-Manners Warning

[![make.fun competition](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/indra260/mom-ditawari-dua-kali/rank.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/indra260/mom-ditawari-dua-kali/reward.svg)](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entry for the make.fun competition "Your Mom's Most Repeated Line"
($2 prize pool, 3 paid places): one line of at most 200 characters,
the sentence a mom repeats most, judged pairwise on authenticity,
specificity, and humour.

## The line

> Kalau makan di rumah orang, jangan nambah nasi sebelum ditawari dua kali—nanti dikira di rumah Ibu nggak pernah masak.

In English, roughly: "When you eat at someone else's house, don't take
a second helping of rice until you've been offered twice — or they'll
think I never cook at home." The warning is repeated before every meal
at a neighbour's or relative's house. Its exact threshold — offered
twice, not once — is one household's table manners, and the final
clause gives away her real motive: not the child's appetite, but what
the hosts will conclude about her cooking.

## What's in this repository

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `DUEL.md` — the fourteen-candidate duel, rubric scores, and why the
  winner beat the runner-up.
- `README.md` — this file: concept, line, and how the entry runs.
- `LICENSE` — MIT license.

## How it works

`main.py` (Python standard library only, fully deterministic, no input,
no network) holds the line as a fixed string, checks it against the
competition gate itself — one non-empty line of 1–200 characters —
writes it as UTF-8 to `/output/entry.txt`, then reads the file back and
fails loudly unless the bytes on disk are identical to the intended
line. Running it twice produces byte-identical output.
