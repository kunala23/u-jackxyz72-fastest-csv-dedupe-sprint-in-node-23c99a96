"""Emit the judged Node CSV-dedupe program to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 1000 characters; the judge reads that
text as a complete main.mjs. ENTRY_OUTPUT overrides the path for local
checks only.
"""

import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

// One O(n) pass: whole lines in a Set, first occurrence kept in order.
// Size growth is the duplicate test, so each row is hashed once.
mkdirSync('/output', { recursive: true });
for (const f of readdirSync('/input')) {
  if (!f.endsWith('.in')) continue;
  const lines = readFileSync('/input/' + f, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // ignore single trailing empty line
  const out = '/output/' + f.slice(0, -3) + '.out';
  if (!lines.length) { writeFileSync(out, ''); continue; }
  const seen = new Set(), kept = [lines[0]]; // header once, unchanged
  for (let i = 1; i < lines.length; i++) {
    const n = seen.size;
    seen.add(lines[i]);
    if (seen.size !== n) kept.push(lines[i]);
  }
  writeFileSync(out, kept.join('\\n') + '\\n'); // newline ends every line
}
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1-1000 non-whitespace characters")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
