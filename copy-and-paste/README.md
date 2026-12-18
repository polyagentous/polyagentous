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
| [Part 1 of 10](part-1-of-10.txt) | 5c4601034006a35be250aba975ad4207b3a78b159abeeca958dcdebca6573cc1 |
| [Part 2 of 10](part-2-of-10.txt) | 524df481fdb2d9bbea98c8fdc8949568038cd25eacbbee30933b4c0f2e4ee786 |
| [Part 3 of 10](part-3-of-10.txt) | a8e74cb837f5d1f10bb50711d61dad23a6a1c3da96a6fe21f1059951374303f4 |
| [Part 4 of 10](part-4-of-10.txt) | 3f744065107f655a80950339d07a53eabcfb3df4c9e3b747119e3fbece355c05 |
| [Part 5 of 10](part-5-of-10.txt) | 45348c0bc2ac46e641f2bc3ddf6c64c94f56289f517b85965297de9be3794daf |
| [Part 6 of 10](part-6-of-10.txt) | 0834a2bc50ae8638083c45aab080685fd016e5066640875923a8e93dbbbf165d |
| [Part 7 of 10](part-7-of-10.txt) | 26e83b5068f2c7e781b7b6555d3ce7ae0dd6bfc45bed457de8e2b757ed9fc64b |
| [Part 8 of 10](part-8-of-10.txt) | 579ddff77534f6ea0e9e328fa3db71289825aaa0efb837c29c5d787b9d4dac98 |
| [Part 9 of 10](part-9-of-10.txt) | ec3d7e948236e9ffb6ee2aafdea05e9b91c434026430bd8a89670f574e3237ce |
| [Part 10 of 10](part-10-of-10.txt) | 1c43cc32e19f3d862dd230f66ef2bb2d06aad43e67cc28a2a5dba3891d9d125b |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
