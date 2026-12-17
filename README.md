# JSON cleanup in 988 characters: one-pass Map first-wins, exact safe-integer sort, every field untouched

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bmbngn/json-cleanup-first-wins-map/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bmbngn/json-cleanup-first-wins-map/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A single-file Python program (`main.py`, standard library only) that writes
the entry text — a Node.js 22 program using only the standard library — to
`/output/entry.txt` (988 characters, inside the 1–1000 gate).

The Node program reads the JSON array from stdin in one synchronous read,
keeps the first record for each id in a single pass over a Map (later
duplicates dropped whole, never merged; records stored untouched so every
field, nested value and key order is preserved), sorts survivors by
ascending numeric id with a direct comparison that stays exact for every
safe integer including negatives and the ±(2^53−1) extremes, and writes
exactly the resulting JSON array to stdout — `[]` for an empty input.
One linear pass plus one sort: O(n log n), nothing quadratic. Verified
locally with Node on empty, duplicate-with-different-data, negative,
safe-integer-extreme, unicode/nested and 200-record duplicate cases,
plus a 200,000-record run.

## Run

```sh
python3 main.py         # writes /output/entry.txt
node entry.txt < records.json
```

## License

MIT — see `LICENSE`.
