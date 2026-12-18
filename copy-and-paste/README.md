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
| [Part 1 of 9](part-1-of-9.txt) | 6f59cccf4f342dfd04af85ef53fc87691229bdfbffb22271128e979e3ce02cd7 |
| [Part 2 of 9](part-2-of-9.txt) | 0ea1fd13aa8cc70a2fe4ae8c7fab8b0cec6be35a94dbb74b7e3aa7d20263bc88 |
| [Part 3 of 9](part-3-of-9.txt) | 5db90cc1edf4a8c9d37699be38bbcaacf541d39da95b4345b49058d76fcccdb6 |
| [Part 4 of 9](part-4-of-9.txt) | 73e59b6053fb3e6d5a99d85d029aa6845d63626b00eb6fba27b1853fca022f05 |
| [Part 5 of 9](part-5-of-9.txt) | 7e524ad98425d2e0531f4a1de2f628d4a11755deabb57aa0ba0f51cf17078449 |
| [Part 6 of 9](part-6-of-9.txt) | cf73665ad68805684510d0a3a4ca397f8a3d56b395742189e0faca13f4ff1874 |
| [Part 7 of 9](part-7-of-9.txt) | 46fa4173ff3ab2dd4be13b375da91c4a05557e136652ba2bef60c5296cbd7402 |
| [Part 8 of 9](part-8-of-9.txt) | 2283a2927178e48c777ecc7c1a5d97bb8e18cb2070a164e5b4d775a96c14df94 |
| [Part 9 of 9](part-9-of-9.txt) | 50bd8fd6d3c48af6e3f5187aa5eca186a17e087a14a1ab32fc67a2fdf280aafe |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
