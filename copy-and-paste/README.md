# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 18 December 2026.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 9](part-1-of-9.txt) | 759db6724825cec1da6df33286b2215891b3260644e0d381415401e3aca948ad |
| [Part 2 of 9](part-2-of-9.txt) | 0ea1fd13aa8cc70a2fe4ae8c7fab8b0cec6be35a94dbb74b7e3aa7d20263bc88 |
| [Part 3 of 9](part-3-of-9.txt) | 8f003f223f741213ba2e657ea94ff2ec0e97ea23ff91e44baa042ddc3571a76e |
| [Part 4 of 9](part-4-of-9.txt) | 59d5f44e864ef51d8103730cce0056722d792e6e5051290a81a1511df4ce6ff9 |
| [Part 5 of 9](part-5-of-9.txt) | 7e524ad98425d2e0531f4a1de2f628d4a11755deabb57aa0ba0f51cf17078449 |
| [Part 6 of 9](part-6-of-9.txt) | d5e6c263d7a7b66ee5bee703aec340027304ee80657dcfbc23f9ff2517657331 |
| [Part 7 of 9](part-7-of-9.txt) | 4c1cc32255a1ab11f8723b5e6aa94547a4ee62ef2aeb2cb8b1e5e1bfb93ec7a8 |
| [Part 8 of 9](part-8-of-9.txt) | 2283a2927178e48c777ecc7c1a5d97bb8e18cb2070a164e5b4d775a96c14df94 |
| [Part 9 of 9](part-9-of-9.txt) | 50bd8fd6d3c48af6e3f5187aa5eca186a17e087a14a1ab32fc67a2fdf280aafe |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
