# 10.4 One checklist, two moments

Purpose: the compulsory checklist, before a handover and on takeover.

Compulsory, run by the agent; the user sees only the result. It lives here, in this file, and is used before a handover (your current agent) and on takeover (your new agent, as the pack check). A closed list, no improvement suggestions. Only the blockers below stop it; everything else becomes an open item, and the result is reported as "Pack check passed; blockers: none; open items: [IDs or none]".
**Blockers (stop):** a missing or unreadable core file; an unreadable ledger; a secret in the pack; a handover code that doesn't match, is expired or was reused; a confirmed pack-owner mismatch; a failed storage test; truly sensitive values stored against the user's recorded choice.
**Open items (never stop the check):** a stale progress checkpoint; "destination confirmed: not yet" or a handoff still waiting to be pasted on arrival; paused routines before Go; an incomplete teammate roster; representative rather than exhaustive routine cards; missing proactive-delivery evidence; pending clean-up; a routine status marked "unclear, review later".
1. Core files present. A stale checkpoint is an open item, and the agent that issued or replaced a handover code updates the checkpoint and changelog in the same step (2.5).
2. Every active routine has a complete card, and every standing approval on it was confirmed by the user in this chat for that routine (one from another platform counts only once confirmed here).
3. No secrets (non-negotiable 2); truly sensitive items follow the user's recorded choice (names only with no values, stored values, or item by item); exclusions respected.
4. Security steps done or reminder set; actual access recorded.
5. Ledger and changelog up to date, one canonical home per item; the user's skills, workflows, working preferences and lessons are in the pack (or named as not carried), local mirrors are listed in the translation file, and the drift check has run, with any drift an open item, never a silent overwrite.
6. Before a handover only: pause plan ready, usage note made (what the chosen security level asks of the user day to day, in one line), check frequency stated, and the handover entry recorded (the code's check value, expiry, intended destination), plus a light restore test on one routine.
7. With teammates only (8.6): roster and inventory confirmed, every moved routine and area has its "run by" (03 index, 07), teammate-held access in 05 with a revocation route or an accepted open item under 8.6, outward-sending routines flagged, and a way to pause and resume each one ready (the evidence is checked at 4.2).
**Strict adds:** a freeze window around travel with a backup owner, sign-ins tested for writing, a restore test per risk type, and a paper rehearsal of handing back.

End of references/safety/10-4-checklist.md: 17 lines.
