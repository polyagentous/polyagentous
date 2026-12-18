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
| [Part 1 of 10](part-1-of-10.txt) | 0c2a4c8a4eb643059f93597fc108631f23f4881ee14880b0b9ba99d7b2f1e7f0 |
| [Part 2 of 10](part-2-of-10.txt) | c754493be3314c655e7aa1f948c5d18dbeb901f65dc9707b9a21f8c13a4218fc |
| [Part 3 of 10](part-3-of-10.txt) | 6736c7045dfcfe815ffea672bdf2ef059618bc16c7d72d43bce43f96c6f06656 |
| [Part 4 of 10](part-4-of-10.txt) | db849317b5cb1b6fa60dc3de0a3c8b86b85e748732119fa035d85244d075af73 |
| [Part 5 of 10](part-5-of-10.txt) | e79599accdb7f7483e9fc577d82aee49837d39a55c191529a07e0abeb32c029a |
| [Part 6 of 10](part-6-of-10.txt) | c738ebbbdb873f443c617a69c10f0744e682936ebf132716131744105638997a |
| [Part 7 of 10](part-7-of-10.txt) | f0b0ed286ba2b078801783918e601433ecdaef390101e2c352c353468de6d988 |
| [Part 8 of 10](part-8-of-10.txt) | e53d582cfad2b263f090d6fc73e013990fa4eaf87ec9aaed2736f7557c6f9bc7 |
| [Part 9 of 10](part-9-of-10.txt) | 8dbd6ad2ea0900c6cd455add8f7cab27ec84d8add64465e14aa1b731ebe6fc09 |
| [Part 10 of 10](part-10-of-10.txt) | 701f23d7cc5b808b2cfab0b5d8a9c24cc7ae7ba97fc589d1b0ac1e15e430c48e |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
