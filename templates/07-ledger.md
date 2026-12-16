# 07 Ledger

Purpose: who owns and maintains what, handovers, requests, open items and backups.

## Maintainer

- Platform:
- Account (short description):

## Ownership

| Area, file or subsection | Owner (agent) | Run by (the owner, or a teammate it coordinates) |
| --- | --- | --- |

## Handover entries

- Code check value (salt and SHA-256 hash; the code itself is never stored; an expired code is never valid):
- Expiry (date and time in UTC):
- Intended destination (platform and short account description):
- Destination confirmed by the user in 3.1 (yes / not yet; recorded by the new agent; your current agent asks you again at closing):
- Status:
- Pauses, per routine (confirmed pause time, last run and identifier where available; no links with tokens, no session IDs):
- "Go" expiry (date and time in UTC):
- Evidence summary (results only; no links with tokens, no session IDs):

## Requests and open items

One line per item. Agents read this index, then only the items that are open for them.

| ID | For (agent) | What | Status | Acknowledged |
| --- | --- | --- | --- | --- |

## Backups

| Date | Where (provider and folder only; no links with tokens, no session IDs) | What it holds |
| --- | --- | --- |

## Last-read changelog entry per agent

| Agent | Last-read entry ID |
| --- | --- |

## Agent subsections

Each agent writes only its own subsection here, in this format.

### Agent: platform and short account description

- Ownership (pending / active), by area:
- Evidence summary (results only; no links with tokens, no session IDs):
- Job identifiers (only where the platform gives them, kept minimal; no links with tokens, no session IDs):
- Open items for this agent (IDs):

End of templates/07-ledger.md: 54 lines.
