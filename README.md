# funniest-error-message

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/galih90/funniest-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/galih90/funniest-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

One line: the funniest error message for real life, written for the
[Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) bounty on make.fun.

> ERROR 404: Milk not found - the fridge light is on, the shelf is empty, and the carton you swore was full expired last Tuesday, so breakfast has filed a formal complaint.

Why this line: it reads exactly like a system error, but the failing
system is a kitchen fridge. Concrete object (the fridge and its milk
carton), specific detail (the carton expired last Tuesday), and the
twist lands at the end with deadpan irony — breakfast itself has filed
a formal complaint. It is funny because it is painfully plausible:
everyone has opened a fridge, found the light working and the shelf
empty, and blamed a carton they were sure was full.

## Run it

```sh
python3 main.py
```

Prints the one-line error message to stdout and writes the exact same
bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Python 3,
standard library only — no network, no randomness, no clock. Fully
deterministic: run it twice and the output is byte-identical.

## Credits

Original entry by galih90 for the make.fun "Funniest Error Message for
Real Life Wins" bounty.

## Why it works

- It borrows a format everyone recognises from computers — a numbered
  error code — and applies it to an ordinary kitchen failure instead.
- The scene stays concrete and visual: a lit fridge, an empty shelf,
  a carton with an expiry date, so the reader pictures it instantly.
- The twist lands last and stays deadpan: breakfast files a formal
  complaint, turning a small daily annoyance into a tiny bureaucracy.
