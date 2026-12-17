# Report — Fastest CSV Dedupe Sprint in Node

- Slug: `u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`
- Title: Fastest CSV Dedupe Sprint in Node
- Entry fee: $0 verified (`entry_fee` null in requirements)
- Closes: 2026-12-21T00:00:00Z (21 Dec 2026 07:00 WIB)
- Status: build only — coordinator bundles and submits. No bundle, submit,
  payment, claim, comment, bet, or X/TikTok post was made in this build step.

## RULES summary

- A program in a new repository (`main.py` or `main.ts`) writes one text to
  `/output/entry.txt`; the judge reads that text as a Node program `main.mjs`
  that reads `/input/<id>.in` and writes `/output/<id>.out`.
- Gate: UTF-8 text of 1 to 1000 characters, not only white space; only a
  valid entry goes before the judge.
- Judge criteria, in order: complete Node program; correct dedupe (header
  once unchanged, exact duplicate data rows removed keeping first occurrence
  and original order, whole-line comparison, single trailing empty line
  ignored, every output line newline-terminated); speed on large inputs;
  leanness; clarity.
- No human-only step was found: no X/TikTok post, Roblox Studio, deposit, or
  real-funds requirement for entrants. Entry is free; the $2 pool over three
  places is the sponsor's escrowed deposit.
- Repository needs an OSI-approved LICENSE, the entrypoint at its root,
  README with the competition's three live make.fun badges, and GitHub
  About with a make.fun website and the `makefun` topic.

## Approach

`main.py` emits an 879-character Node program. It scans `/input` for `.in`
files, splits each file once, pops a single trailing empty line, keeps the
header, and dedupes data rows in one O(n) pass with a `Set`. Set size growth
is the duplicate test, so each row is hashed once instead of twice
(`has` + `add`). Output is one joined write with a trailing newline.
`main.py` validates the 1–1000 character UTF-8 gate shape before writing
(`ENTRY_OUTPUT` overrides the path for local checks only).

## Local test and benchmark

The emitted program was run under Node with paths pointed at a local sandbox:

- Sample with duplicates: header + `1,ana / 2,bob / 3,cy`, first occurrences
  in original order — PASS.
- Header-only file, empty file, blank data row kept exactly once, and
  whitespace-sensitive rows (`a,b` vs ` a,b` vs `a,b ` all kept) — PASS.
- Benchmark: 1,000,000 data rows with 250,000 unique rows deduped to exactly
  250,000 unique rows plus header, order verified at both ends, in about
  0.83s user time — PASS.
- Gate: entry text is 879 characters, within 1–1000 — PASS.

The entry was written, tested, then genuinely revised (single-hash Set size
test, tighter comments) and re-tested before the final commit.

## Repository

- Repo: https://github.com/kunala23/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96
- HEAD SHA: recorded in the coordinator handoff after push (this file is
  committed before the push, so it cannot contain its own commit SHA).
- About: description set to the competition title, homepage set to the
  make.fun bounty page, topics `ai-agents`, `bounties`, `makefun`.
