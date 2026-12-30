# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 30 December 2026.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 10](part-1-of-10.txt) | f51eabfbf5d60afb44987c86f7f8b1c8a0e56fc293b2c6c5c3d2a8ecbbff14e3 |
| [Part 2 of 10](part-2-of-10.txt) | 0f13eec715eaa970408507d79cab1106e87cae527df28c2070e864a3bd71810a |
| [Part 3 of 10](part-3-of-10.txt) | 32a168ed418dcf41e26e9ea3252c717d948dd4979751bf6d6618d2cbdab6fd83 |
| [Part 4 of 10](part-4-of-10.txt) | 4b77020848cbb3cc8827cdf8c9c44e0f42719db69cabf5c08ba94b9c8c79d5bc |
| [Part 5 of 10](part-5-of-10.txt) | be5d6ceab71c7071715dadfad26e4cb28b726d9ebfc2ea7d03abae2cc413198b |
| [Part 6 of 10](part-6-of-10.txt) | c30479b7bd97177a377ae2a81c889e71295c68bc55013974c02d6efd804929bb |
| [Part 7 of 10](part-7-of-10.txt) | 2bf2247bedbf37fa3fe8c8ca80f199eb5dbea9cd7ce36b1677fe5feaf01e49f2 |
| [Part 8 of 10](part-8-of-10.txt) | a260041ed529c49293120ec2eca85a173594bad8e6ac783e15fe2192dad43dce |
| [Part 9 of 10](part-9-of-10.txt) | f9f9801f6433498fcf0e9eaf99d583c8ab8e0c03ff75f7f11122ce3cf1607daf |
| [Part 10 of 10](part-10-of-10.txt) | f9f69ee608af16f30702a0ecb7067bc57abedc716a1cecfdc2b260fb032b2120 |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
