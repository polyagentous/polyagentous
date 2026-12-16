# Part 2: Building the pack (your current agent)

Purpose: drafting, gap questions, security, checks and the end of building.

**Bold** marks the recommended option.

**2.1 Drafting.** Before drafting any pack file, the agent loads the rules in 10.2 and 10.3 and shows where to check the platform's privacy and training settings: Done / Skip for now, with no recommended option. On Skip, it says plainly: "Under your current settings, what we draft here may be kept and used for training." It drafts the files one at a time from its own memory and what the user says (other sources, such as mail, calendar or files, only one by one with the user's yes) (profile, areas, routines, shared state, connected services, sensitivity register), in the chat by default, and the user confirms each (**Looks right** / Change something) before the next; confirming counts as the user saying it, that day. When the pack is written, confirmed drafts are written as confirmed, without showing them again, where the storage connector allows it. The technical files (index, ledger, changelog, translation file) are created quietly and shown in one short summary with counts at the end of Part 2. Throughout Part 2, the recommended default is the obvious one-click path, only exceptions are asked, and each file comes with its one-line purpose and no further explanation. After each file, the checkpoint records chapter and step only, never content. Private messages, contact lists and other people's details are left out by default. Anything uncertain is treated as highly sensitive and left out entirely for now: no values, no placeholders. It also creates its own translation file (8.3). **Teammates (8.6):** if your current agent coordinates teammates, it first confirms the roster and which teammates are in, then takes the inventory as in 8.6 (counts, "these are all", your confirmation, held access in 05), with details only for the areas that move, one line per item with who runs it, outward-sending routines flagged.

**2.2 Gap questions only.**
- **Timezone rule:** Follow me / Fixed, with the fitting one marked. Exceptions go on the card.
- **Unclear routine statuses (conditional):** counts plus the unclear ones. **Accept now, review later** / Change some.
- **Sensitive check:** a one-screen summary by kind and source, and what was left out. Highly sensitive items will be pointers. **Fine as is** / Let me check and change it / Show me how it's applied. Wanting a value stored is noted as a preference only.
- **Side by side, the split:** counts per area and agent, plus exceptions. **Accept now, review later** / Change some areas / Something else. Splitting decides who does what, not who can read the pack: every agent with access reads all of it, connector map included. Services that allow only one login at a time are marked exclusive-use, with one named owner.
- **"Review later"** always creates a dated open item in the ledger.

**2.3 Security (minimum check).**
- **Security level:** Basic / **Strong** / Strict. The steps for that level are shown.
- **Two-factor:** "Is two-factor login or a passkey on for this storage account?" Yes / **Not yet, show me how** / Later. "Later" means the pack is written without highly sensitive items, with the Level 1 reminder (checked straight away, date shown, fallback in the ledger).
- Then the pack is written to storage (if not already).
- **Opt-ins (conditional), item by item, at the moment a value is actually added:** one short risk line, the same at every level, which also says that 06v is a separate file, not a separate permission (any agent with access to the pack folder can open it), then **Keep as a pointer** / Store the value. At Strict, the agent recommends a pointer more firmly but respects the choice. If two-factor was deferred, this happens only once it's confirmed, whenever and by whichever maintainer that is.

**2.4 Safety checks (silent unless blocked).** The compulsory checklist and a light restore test (10.4).

**2.5 End of Part 2.**
- **Pack only:** the agent becomes maintainer, states its batched check frequency (changeable), and gives the final line matching its capability ([final lines](../fixed-wordings/final-lines.md)).
- **Full move and side by side, two-factor still deferred:** the handover waits by default. One separate question: "Two-factor login isn't on yet, and a handover is when your pack is most exposed. Secure it first?" **Secure first, then hand over** / Hand over now and accept the risk. If the user goes ahead, the Level 1 reminder moves to the maintainer's open items in the ledger.
- **Full move and side by side:** the agent creates the handover code, records the handover entry (the code's check value, expiry, intended destination) in the ledger ([Paste 2](../fixed-wordings/paste-2-handoff.md)) and shows Paste 2 with one line outside the block: "Paste this into your new agent on [platform], signed in as [account description]. It will tell you first who it is; if that doesn't match, stop there and come back to me." Plus: "Never screenshot or share it: it holds your pack location and a live code." The destination can still be corrected before you paste. It stays owner and maintainer, and keeps every routine running.
- **Opted-in values, before Paste 2,** if 06v exists (every handover, side by side included): it lists them by kind only and says plainly: "Every agent with access to your pack can open 06v, the values you opted in. May your new agent have that access too?" **Yes** / No. If no, 06v is moved out of the pack folder before the pack is shared: kept with your current agent only, or removed.

End of references/journey/part-2-building-the-pack.md: 30 lines.
