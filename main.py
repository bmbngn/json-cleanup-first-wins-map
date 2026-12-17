"""Write the JSON cleanup program (the entry text) to /output/entry.txt.

The judged text is a Node.js 22 program using only the standard library.
It reads the whole JSON array from stdin in one synchronous read, keeps
the first record for each id in a single pass over a Map (a later
duplicate is dropped whole, never merged), sorts the survivors by
ascending numeric id, and writes exactly the resulting JSON array to
stdout.  Records are stored and re-emitted untouched, so every field --
nested objects, unicode, number formats as parsed values -- is
preserved; an empty input array yields an empty Map and prints [].

Two details are deliberate.  First, the comparator compares ids
directly instead of subtracting them: a.id - b.id can overflow the
safe-integer range for ids near opposite ends of it, while the direct
comparison is exact for every safe integer, negatives included, so
-5 sorts before 3 and never as the string "-5" after "3".  Second,
there is no logging and no trailing decoration: stdout is the JSON
array and nothing else.  Total work is one linear pass plus one sort
of the survivors, O(n log n), with no quadratic rescans.

Edge cases checked locally by running the emitted program under Node:
empty array in, [] out; a duplicate id carrying different data (the
first record survives whole, the duplicate's extra fields never leak
in); negative ids interleaved with positive ones; ids at both
safe-integer extremes, 9007199254740991 and its negation, ordering
around zero; unicode strings and nested objects/arrays preserved
byte-for-byte in value and key order; and a 200,000-record input with
heavy duplication, which the single Map pass handles without any
per-record rescanning of the survivors.  The Map key is the numeric
id itself, so id equality is numeric equality -- no string coercion
can split one id into two buckets or merge two ids into one.
"""

import os

PROGRAM = """// JSON cleanup: keep the first record for each id, sort by numeric id.
// One pass into a Map, then one sort -- O(n log n), nothing quadratic.
const fs = require("node:fs");

// The input is always a valid JSON array; read all of stdin at once.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// First record per id wins, stored untouched so every field is
// preserved; a later duplicate is dropped whole, never merged.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Ascending numeric id, negatives included. Compare ids directly
// instead of subtracting: exact for every safe integer, where a
// difference of two large ids could overflow the safe range.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, nothing else ([] if input was []).
process.stdout.write(JSON.stringify(survivors));
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
