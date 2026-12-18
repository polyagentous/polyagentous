# 07 Ledger

Purpose: who owns and maintains what, handovers, requests, open items and backups.

## Handover entries

- Code check value (salt and SHA-256 hash; the code itself is never stored; an expired code is never valid):
- **Expiry (date and time in UTC):**
- **Pack owner account (real name or handle):**
- **Receiving storage account (real name or handle) and access (owner / editor / viewer):**
- **Intended destination (platform, platform account, and storage account if different):**
- Destination confirmed by the user in 3.1 (yes / not yet; recorded by the new agent; your current agent asks you again at closing):
- **Status (issued / destination confirmed / pack checked / storage tested / confirmation sent / closing verified / Go pending / active / partial / context-only / rolled back):**
- Pauses, per routine (confirmed pause time, last run and identifier where available; no links with tokens, no session IDs):
- "Go" expiry (date and time in UTC):
- **Evidence summary (results only; no links with tokens, no session IDs):**

## Maintainer

- **Platform:**
- **Account (real name or handle):**

## Ownership

| Area, file or subsection | Owner (agent) | Run by (the owner, or a teammate it coordinates) |
| --- | --- | --- |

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

### Agent: platform and account name

- **Ownership (pending / active), by area:**
- **Evidence summary (results only; no links with tokens, no session IDs):**
- Job identifiers (only where the platform gives them, kept minimal; no links with tokens, no session IDs):
- **Open items for this agent (IDs):**

End of templates/07-ledger.md: 56 lines.
