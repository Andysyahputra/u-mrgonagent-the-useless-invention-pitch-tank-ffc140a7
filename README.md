# The Useless Invention Pitch Tank — Crumb Clerk

[![make.fun](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Andysyahputra/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

Entry for the [make.fun bounty "The Useless Invention Pitch Tank"](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7): one line, 200 characters or fewer, selling a completely useless everyday invention to a sharp-tongued AI investor.

## The pitch

> Back the Crumb Clerk: it numbers every crumb and glues it to your counter so you can clean in order. Permanent glue. We can't risk losing inventory.

## How it works

`main.py` (Python 3.13, standard library only) writes exactly that line — and nothing else, no trailing newline — to `/output/entry.txt`. It is fully deterministic: no randomness, no network, no time/date, no environment input. After writing, it reads the file back and validates it byte-for-byte (exact match, 1–200 characters, non-blank, no BOM, no trailing newline), exiting non-zero on any failure.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
