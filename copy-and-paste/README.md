# Copy-and-paste parts

Purpose: the whole skill in numbered parts, for an AI that can't open links.

Only take these parts from the official repository, github.com/polyagentous/polyagentous, opened yourself, never through a link someone sent you. You can also start from the friendly front door, polyagentous.github.io, which links to that official source. A fake copy can compute its own checksums, so a matching checksum proves the paste is complete, not that it's official.

How to use them:

1. Open each part below, copy everything in it, and paste it into your AI, in order, each part as its own message.
2. Then paste the start prompt from the [main page](../README.md).

Each part says its number, the skill date, how many lines it holds and its own checksum, and ends with an end marker. Your AI checks these before it starts and computes each checksum with a tool, or stops. This route makes a snapshot only.

The checksum is the SHA-256 of the lines between the start and end markers, each with trailing whitespace removed, joined with line feeds, no final line feed, blank lines at the start and end ignored, encoded as UTF-8 without Unicode normalisation. The same checksums are listed below.

Skill date: 28 December 2026.

| Part | SHA-256 checksum |
| --- | --- |
| [Part 1 of 10](part-1-of-10.txt) | 0ec2ba813b151d4a7830447930374d0242c1a161f550b1c7e6c1031e92194c7f |
| [Part 2 of 10](part-2-of-10.txt) | f0772ad4d4bddcaa49e081ac0c4eb3dfbe0eb39dafbda7b448711ffa00198dd6 |
| [Part 3 of 10](part-3-of-10.txt) | 0d0827bd25e6f48b7064c677cce9711e2667d5b7039d7d1a5c93037b9a045538 |
| [Part 4 of 10](part-4-of-10.txt) | 81c656a0e43a4df46bb2c39024368769c5baccd406d7b8b6c1d5194839568c21 |
| [Part 5 of 10](part-5-of-10.txt) | cb55b68f80c930bd356e8a3cd4504a8a456e169d63e42b79442e1d5e86aaf5af |
| [Part 6 of 10](part-6-of-10.txt) | 58dd4ece55b5cb8e8e86403f976af24db1dd4809ad10a1f13b1caa0685850dcf |
| [Part 7 of 10](part-7-of-10.txt) | c8825a6ec968913be492e1e86083bb3c4f68d779092501733d51788d3af2df82 |
| [Part 8 of 10](part-8-of-10.txt) | 1080fad4ec35d492850bdd5a7c36e2a8a75c04484f3cd6b86a73f04c9a706465 |
| [Part 9 of 10](part-9-of-10.txt) | 39c6b6c84b0e5de024bd4d6b9b861ed04c87211ff93f9db2d5aa7639be073e93 |
| [Part 10 of 10](part-10-of-10.txt) | 2bc4d5b45bb32a6f8455679eb55559eedeb8de3f05a61ff630f453c7c19d7809 |

These parts are generated from SKILL.md, references and templates by tools/copy_and_paste.py. Don't edit them by hand.
