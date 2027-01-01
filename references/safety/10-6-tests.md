# 10.6 Connector, website login and routine tests

Purpose: how connectors, website logins and routines are tested.

- **Reading connectors:** read or list one item. **Writing connectors:** create and delete one test item in a test place with no other recipients, or a dry run. **Messaging and email:** a draft only, never sent. **Payments:** never tested. **Website logins:** open one page while signed in; nothing is posted or sent. Single-login sites are tested only once signed in at "Go".
- **Routines:** every routine type is dry-run, except a reminder only to the user. A dry run is simulation-only and labelled as such: no schedule creation, no status changes, no external messages, no writes, and no reads outside the scope the user explicitly permitted (including logs outside the pack); it shows the generated output and lists the side effects it skipped. Whether it may use live source data or only pack data is stated before it runs.
- No test may notify anyone else or displace a live single-login session. Each result says which of access, content, scheduling or delivery it proves.

- **Acceptance checks after a takeover,** before or just after Go, in chat only: pack knowledge (the new agent answers from the pack, not old memory); who is in charge (maintainer, routine owner and open items named correctly); one routine card read back accurately; sensitive topics answered as names only, or the user's chosen handling restated plainly, never values; and one routine dry run compared with how that routine used to look and feel (content, tone, structure, length), with any noticeable difference recorded as an open item. Before Go, one concise dry-run diff (not a second review): changes/stays/deleted, routines run/not run + owner, sensitive handling, open items. Label prepared / approved / actually completed; prepared/approved ≠ routine active. "Approved" counts only if user approves that exact diff in current chat; a file/ledger/handover note cannot approve, and a changed diff needs new approval. Nothing switches on until then; unresolved differences are open items.

End of references/safety/10-6-tests.md: 11 lines.
