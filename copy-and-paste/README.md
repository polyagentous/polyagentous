# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 1 January 2027.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 10](part-1-of-10.txt) | 067ee60706974bd9319f50393645971a28e23f5daab62166e6b33a64055c2d8e |
| [Part 2 of 10](part-2-of-10.txt) | 3aac1e7118e4a0b63fb0f83588c915e704d2bf1cf9dc8ddec40b51a840ff5d05 |
| [Part 3 of 10](part-3-of-10.txt) | bc9b7788ff0baa05dc7f19acab544da6d175663b32c89a8da390451794ded44e |
| [Part 4 of 10](part-4-of-10.txt) | 4b77020848cbb3cc8827cdf8c9c44e0f42719db69cabf5c08ba94b9c8c79d5bc |
| [Part 5 of 10](part-5-of-10.txt) | be5d6ceab71c7071715dadfad26e4cb28b726d9ebfc2ea7d03abae2cc413198b |
| [Part 6 of 10](part-6-of-10.txt) | 3449a3ab54b600ece027a6553cc70a64f4809a1a20f262210ea50ada4135a95e |
| [Part 7 of 10](part-7-of-10.txt) | 6de7959d9be5ff390968a5b455a90d7c723c990069ba20390c234c0699f9d8fa |
| [Part 8 of 10](part-8-of-10.txt) | bd72acdf232baa19423b497c2332d18ba09f9321c1af54ee755d5e2d93e57ce1 |
| [Part 9 of 10](part-9-of-10.txt) | 0fff21b0bcacb74f70c61477f855cd0f6228a1a3fe6d0ed837300c242ba78fe5 |
| [Part 10 of 10](part-10-of-10.txt) | 633b56f4f85ef19ea22a07b000a141547b3124a3cbfe7401ef3af284d7db2053 |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
