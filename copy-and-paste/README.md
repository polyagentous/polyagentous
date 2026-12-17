# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 17 December 2026.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 7](part-1-of-7.txt) | e8cc70223e2684cc1c038ab64433c1d6afebb9982be18f6079c673f8b75da215 |
| [Part 2 of 7](part-2-of-7.txt) | 0267031781759bf4eb69e39cba42ba3b5e6a77a708886941b5cb539bb525ef28 |
| [Part 3 of 7](part-3-of-7.txt) | f1f87f22cf8843d3c507f793c2b2dbbb310d524c462b95db94b84b2f1990b101 |
| [Part 4 of 7](part-4-of-7.txt) | 7b0e674091311b309b6eec02efb89af0fa18bafeb36e9a64faf6d287a90842cb |
| [Part 5 of 7](part-5-of-7.txt) | fad0a29fd44f0a19e2ccf0090a1ea15016bdafc7b1c895debe110145f9337067 |
| [Part 6 of 7](part-6-of-7.txt) | 742cec1abf84d842aef215662233e80390d0444d42f9e3f53e094b2a41bdd437 |
| [Part 7 of 7](part-7-of-7.txt) | 342e545b981611b6095bfa329b48f9f44323ead74c757ceb82d3e8c555eae9cd |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
