# Fastest CSV Dedupe Sprint in Node

[![make.fun competition](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/kunala23/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/kunala23/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun competition
[Fastest CSV Dedupe Sprint in Node](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes the judged Node program (879 characters) to
`/output/entry.txt`. That program reads each `/input/<id>.in` CSV and writes
`/output/<id>.out`: header once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as whole
lines, a single trailing empty line ignored, every output line ending in a
newline. It dedupes in one O(n) pass with a `Set`, hashing each row once
(size growth is the duplicate test), and writes one joined string.

Local check:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
```
