# The handoff message

Purpose: the handoff and the handover code, word for word.

The agents fill in the brackets. The pinned address is the raw text address of SKILL.md at one release commit: https://raw.githubusercontent.com/polyagentous/polyagentous/ followed by that commit and /SKILL.md. The README's start prompt carries the current one; in the handoff message, your current agent uses the exact address it loaded the skill from (or the one in the start prompt the user pasted, on the copy-and-paste route).

From your current agent, pasted into a new chat in your new agent. The same for every multi-agent case; it names no agents.
~~~
POLYAGENTOUS HANDOFF
Hi! I'd like to explore working with other agents. Here's what that means for us. Read it all before you act.
Load the polyagentous skill from [pinned address] and follow the steps for taking over. My pack is at [pack location]. Pack owner account: [account name]. New agent platform account: [account name]. Receiving storage account: [account name], access: [owner / editor / viewer]. Handover code: [code]. Talk with me in [your language].
~~~
**The handover code:** 20 random characters from a tool or the platform's random source; with neither, the agent stops and asks you to make the code, and the salt the same way, with your password manager's generator (no look-alikes: no 0, O, 1, I or L), single use, valid for at most 24 hours (its expiry is recorded as a date and time in UTC), and void only after a code mismatch, expiry, reuse, a "No, wrong agent" answer, a second "Not sure", a confirmed pack-owner mismatch, or whenever a replacement handoff is issued, so only one code is ever valid (3.1, 3.2). A correctable mix-up, such as the owner account confused with the receiving account, keeps the same code and resumes from the same step. When it's created, the ledger records its check value with its expiry, the pack owner account, the receiving account and its access level, and the intended destination in plain words (for example "your new agent on [platform], account [name]"); the checkpoint in 00 and the changelog are updated in the same step. The code proves the paste is current, not who received it; you check your new agent's stated platform and account against it before anything else happens (3.1), and your new agent checks the ledger too (3.2).

**The check value in the ledger:** a salt of 16 characters from the same alphabet and random source, stored beside the SHA-256 hash of the salt followed by the 20 characters in capitals, without spaces or hyphens, written in lowercase hexadecimal; the checking agent first puts the pasted code in capitals without spaces or hyphens, then hashes the salt and the code and compares. The code itself is never written to the pack or the ledger. If either agent can't compute this hash with a tool, it stops and tells you to use an agent that can. An expired code is never valid.

**Never screenshot or share the handoff message:** it holds your pack location and a live code.

Give this to the user on its own as one distinctive embedded text block with a copy symbol where supported, with nothing extra inside it; put any explanation outside the message.

End of references/fixed-wordings/paste-2-handoff.md: 21 lines.
