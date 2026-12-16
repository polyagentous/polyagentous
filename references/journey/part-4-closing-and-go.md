# Part 4: Closing and Go

Purpose: the closing check, the pause, "Go", rollback and the reset.

**Bold** marks the recommended option.

**4.1 Closing check (your current agent).**
- The code must match its check value and be valid. Any mismatch invalidates it and stops the handover.
- The pack version is checked against the handover entry; newer changelog entries are allowed if listed.
- It asks you directly: "Did this confirmation come from [intended destination]?" Yes / No. No stops the handover and voids the code; the ledger's flag alone never counts.
- In side by side: no routine active in both agents (teammates count as your current agent), every area with exactly one owner, and every exclusive-use service with one owner. Any doubt means your current agent keeps that item, as an open item.
- The rest is checked against the pack and your new agent's report: a check, not proof.

**4.2 Pause and hand to "Go" (your current agent).**
- It marks the handover "closing verified", retires the code, and records a "Go" expiry, as a date and time in UTC (default: two days), in the ledger. It owns the reminder for that date (your new agent only as a fallback, 3.6). If neither agent can schedule, it says plainly: "There's no automatic reminder. Please say 'Go polyagentous' soon, or come back here to roll back."
- **Pausing (one rule for every routine, its own and its teammates'):** it pauses each moved routine now; for a teammate's routine it asks that teammate, or gives you a checklist naming the exact routine. A pause counts only with evidence: paused status or no next run shown by the platform (with the routine's identifier where available), or your confirmation naming that routine; a teammate's own word isn't evidence. Unverifiable means failed. Each routine's confirmed pause time, and its last run where available, go in the ledger. If any pause fails, every routine already paused is resumed and confirmed, the failed one becomes an open item, and only then: **Try again** / Keep that routine here, move the rest (this narrows the move, with the user's agreement) / Roll back. Closing restarts only from that restored state. A resume that can't be confirmed becomes a named open item. A routine with tolerance "exact" keeps running here until "Go": then your new agent asks you to pause the original (your confirmation naming it) before it switches its own copy on, so it never runs twice. **Sign-out, only once every pause holds:** it signs out of each moved exclusive-use service, and so does each teammate holding one (asked, or by your checklist). It counts with the service showing no session for that agent, or your confirmation naming the service (never a teammate's own word), recorded in the ledger. An unconfirmed sign-out is a failed closing step: your new agent doesn't sign in to that service, which stays a pending open item, with the routines that need it, until confirmed.
- Ownership, the maintainer change and the name sweep stay pending.
- Only then does it say: "Last step: open your new agent and say 'Go polyagentous'. Until then, the routines that are moving are paused." No final line yet.

**4.3 Go (your new agent).** On the exact phrase "Go polyagentous", it:
1. checks "closing verified" in the ledger;
2. lists anything that fell due between each routine's confirmed pause time (or its last run, if later) and now, routines and one-offs alike, for the user to choose per item, before anything is switched on: **Run now** / Skip. Anything with an outgoing action is never caught up silently;
3. creates or switches on its routines and verifies each one's next run and delivery destination in the real platform; "Run now" items run once their routine is on;
4. connects the exclusive-use services last, only for routines that started and only where the sign-out is confirmed (4.2). A failed sign-in to one counts as a failed start for the routine that needs it (item 5 below), and a routine is recorded "active" only once its exclusive-use services are connected;
5. records "active" only for what succeeded. If a routine fails to start, it tells the user plainly which one and why, and offers to retry or fix the cause (for example a missing sign-in). Only if that fails does it hand the routine back to your current agent as an open item, with one line telling the user to ask your current agent to resume it; your current agent resumes an exclusive-use service that routine needs only after your new agent confirms it isn't signed in, or the user has revoked the new session;
6. becomes owner of what's active (and maintainer, in a full move), applies the name sweep to current-owner sections (never the history), states its batched check frequency, and gives the final line only when the move is done. **Done** means everything meant to move is either active with your new agent, or kept with or returned to your current agent with the user's agreement to narrow the move, every teammate's original of a moved routine is confirmed paused, and open items are recorded. Only then is the checkpoint cleared. Otherwise it gives a pending line naming what's still running and where (your current agent or one of its teammates), for example: "Almost done: [routines] are still with your current agent. [What to do next]."
- **Honest limit:** exactly-once can't be guaranteed across platforms. This design avoids overlap by pausing before "Go", and covers the gap by asking.

**If Paste 3 or "Go" never comes.** At the "Go" expiry (or the code expiry, if Paste 3 never arrived), your current agent asks: **Roll back and resume my routines** / Wait two more days. It flags any moved routine paused for longer than its normal interval, so an urgent reminder isn't missed.
- Whichever agent you tell to stop, roll back or change the goal, current or new, voids the code at once and gives you the provider-side revocation list below from your new agent's translation file.
- Rollback (and also stop or change goal) means your current agent, straight away:
  - first gives you, to copy or export, the revocation list for every connector, website login and session your new agent created in Part 3, with where to revoke each at the provider (from its translation file, or from your new agent), and says plainly: "Until you revoke these, your new agent may still have access to those services, not just a copy of your pack.";
  - then revokes the pack sharing to your new agent's account and retires the code;
  - resumes only the routines this handover paused, and signs back in to the exclusive-use services signed out at closing, its teammates' too, under the pausing rule (4.2): each confirmed, or a named open item;
  - marks the pending entries cancelled and records all this in the ledger.
- Clean-up inside your new agent (prepared routines, a pasted memory block and copies) stays a request with an expiry; its translation file goes last (10.5).

**4.4 Full move only: the reset.** At closing, your current agent states the default, not as a question: "I'll ask about tidying up here 30 days after 'Go'." **OK** / Change (one click to pick another date). The date counts from the "active" date in the ledger, so a late "Go" moves it too. It says whether this reminder is automatic, and the reset date also goes in the ledger as an open item, so the new maintainer raises it if your current agent can't. When it comes, the agent asks only if "active" is recorded (otherwise it asks the rollback question above). It lists any routines that haven't run yet in the new agent, then asks, for itself and its teammates alike (held access from 05), through your current agent or your checklist: **Keep everything** / Cut access only / Full reset, as defined in 10.5, then confirms each item one by one.

End of references/journey/part-4-closing-and-go.md: 40 lines.
