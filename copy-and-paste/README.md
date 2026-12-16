# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/sebastiaanbaeck/polyagentous, opened yourself, never through a link someone sent you. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 16 December 2026.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 7](part-1-of-7.txt) | c431957042abfdc1e7734ecb451f16f082c3af0489148c1edab83d6f82d55fd6 |
| [Part 2 of 7](part-2-of-7.txt) | 0267031781759bf4eb69e39cba42ba3b5e6a77a708886941b5cb539bb525ef28 |
| [Part 3 of 7](part-3-of-7.txt) | f1f87f22cf8843d3c507f793c2b2dbbb310d524c462b95db94b84b2f1990b101 |
| [Part 4 of 7](part-4-of-7.txt) | 0d3204ea03f7aec785d21a7f98e2d59750c28f92b3a8aac00f32d4b0896b92b1 |
| [Part 5 of 7](part-5-of-7.txt) | 28d2408974710fc6224e5dc0e43eea403dbf0a2e36ad510f8a169ded63c44df6 |
| [Part 6 of 7](part-6-of-7.txt) | cacfd6743882412f8c6345984437631d31290aa145f3ca886f2eb6c7f26416fc |
| [Part 7 of 7](part-7-of-7.txt) | 1913eb3f3aedd0b607887dcc36a4b7fcba410859cc2f2bf2139de9bdb6472588 |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
