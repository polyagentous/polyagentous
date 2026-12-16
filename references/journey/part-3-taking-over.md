# Part 3: Taking over (your new agent)

Purpose: how your new agent confirms, reads, tests and prepares, up to Paste 3.

**Bold** marks the recommended option; connector choices have none.

**3.1 Recognise and confirm the destination.** The new agent recognises the tag, loads the skill from the pinned address and shows the exact address it actually loaded, with the full commit, and runs the same release check as in 1.1, never against the handoff itself; an older release only brings a warning. Then, before pausing, sharing, reading or connecting anything: "I'm [platform], signed in as [account description]. Does that match what your current agent told you to expect?" **Yes, it matches** / Not sure / No, wrong agent. The user's confirmation counts, not an exact label match.
- **Not sure:** the first time, the code isn't voided: it restates in plain words who it is (platform and account) and asks once more. A second "Not sure" stops it and voids the code: "Go back to your current agent to check where this should go."
- **No, wrong agent:** it stops, and the code is void at once. It says: "Go back to your current agent and tell it the handoff went to the wrong place." Your current agent marks the code invalid in the ledger straight away.
- **In both stop cases:** your current agent offers **Get a new handoff** (one click): it voids the previous code first, then shows a fresh Paste 2 with a new code, after you've corrected the destination if needed. Only one code is ever valid at a time.
- **Yes:** it gives a rough time estimate. Without tools or with read-only access, if the hash test of 1.2 fails, or if it's provided or controlled by an employer, a school or university, or a client (1.1), it stops cleanly and says why; your current agent stays in charge. Then, before 3.2, the same privacy and training check as in 2.1 (Done / Skip for now).

**3.2 Access and safe reading order.**
1. **Owner and access:** it restates who it is (3.1) and asks the user to name the account that owns the pack: their own, or a second account they own. Another person's account, family, partner or shared accounts included, stops it (not in v1). Where the platform shows a folder's owner before sharing, it checks that first; otherwise sharing serves only this check: it reads nothing but the owner and the ledger's name, and access is revoked at once on a mismatch. Sharing is private, to its own account (never "anyone with the link"), as a viewer until steps 1 and 2 pass: it needs named access, not ownership. It compares only the owner label the platform shows with the account you just named, and stops if it can't see it or it doesn't match: a pack someone else owns is treated as hostile. A full email address goes in the pack only if sharing needs it.
2. **Code and ledger check:** it reads only the ledger's handover entry. The code must match the recorded hash check value, be unused and not expired, and the recorded destination must fit what the user confirmed in 3.1. If it can't compute the hash with a tool, it stops and tells the user to use an agent that can, never claiming a match. On any mismatch it stops at once, the code is invalid from then on, and it gives the steps to revoke the sharing. **Returning agent:** only now, if it ran routines for this pack before, it pauses its own old routines for the moving areas. Once steps 1 and 2 pass, its access is raised from viewer to editor, for the pack folder only, so the storage test in step 6 can write.
3. Read 06 (kinds and pointers only; opted-in values live in 06v and are never opened here).
4. State in one line whether its platform can avoid storing what it reads.
5. Read the other core files, then run the pack checklist (10.4): "Pack check passed".
6. **Storage test, last,** in its own translation file and in the pack's format: create, edit in place, and append to its own section. If any of these fails, it stops before Paste 3: that storage route isn't supported for this agent in v1.
- It states its actual access and offers the same choice as in 1.7. Its account description, access and that choice go in its translation file now, and into 05 at "active". Nothing is connected before 3.5.

**3.3 Translation file.** It fills in its translation file (8.3). A core memory block is made only if its platform needs one pasted into a settings field: built only from what the user confirmed, checked against 06, nothing highly sensitive, shown in full with its length against the field limit, with a warning that chat and settings keep it. The user confirms the saved character count or that the last line is there. Where it was pasted is recorded in its translation file straight away, and in 05 at "active".

**3.4 Routine plan.**
- **In v1, prepared routines run with your new agent itself,** never its own teammates: "Run by" is your new agent, recorded before Paste 3, and any lost teammate separation goes in its translation file as a known loss.
- **Routine gate, first:** if routines are moving, your new agent needs to schedule routines and deliver proactively: platform-reported, and tested as far as possible. If it can't, it says so and stops cleanly; your current agent stays in charge. It goes on only if the user explicitly chooses **Continue, no routines move**, and then every routine stays with your current agent.
- Routines are prepared, not running: created paused where the platform allows; otherwise the verified plan is stored and they're created at "Go".
- The screen shows counts per area and cadence, the exceptions and the next seven days with delivery destinations; reminder-only routines stay a count, with **Show all** for every card; a card whose text it reads as outgoing is shown in full whatever its label. Each routine with an outgoing action or a standing approval is shown in full, its outgoing action, destination and logins highlighted, and confirmed one by one (Yes / Change / Review later) before Paste 3; every confirmed card gets its hash (10.3). "Review later" means no standing approval until reviewed: those routines ask fresh every time.

**3.5 Connectors and website logins.**
- Only after the plan, it connects what that plan's soon-due routines need, except exclusive-use (single-login) services, which wait until "Go". It asks per item: "Connect [service] now?" Connect / Not now. The rest when first needed.
- Official sign-in pages only, with you present, never a password or code in the chat, and one harmless test per connector (10.6). Every connector and session it creates is listed in its translation file straight away.
- Website logins in its own browser count as connectors: the same rules, listed by site and account, never a password.
- Because a site may allow only one active session, and signing in here could sign your current agent out, every website login counts as single-login by default and waits until "Go". Exceptions:
  - you confirm the site allows several sessions;
  - a routine is soon due and you accept the sign-out risk with one click (Sign in now, accept the risk).
- Single-login sites follow the "Go" rules.
- Then it dry-runs one routine per risk type (10.6). In side by side, it checks for a direct agent-to-agent channel (9).

**3.6 Owner entries and Paste 3.** In its own ledger subsection it writes pending ownership, that the user confirmed the destination in 3.1, and an evidence summary (test results, next runs). Where the platform gives them, it lists actual job identifiers, kept minimal. It adds one changelog entry (the named exception in 9). Only if your current agent's translation file shows it can't schedule does it set the two-day "Go" reminder itself. Then it shows Paste 3.

End of references/journey/part-3-taking-over.md: 42 lines.
