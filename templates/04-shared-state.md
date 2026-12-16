# 04 Shared state

Purpose: small append-only logs that more than one agent needs. Created only when needed.

Large, sensitive or fast-changing state stays outside the pack, with dated snapshots at handover.

## Log

| Entry ID | Date | Agent | Entry |
| --- | --- | --- | --- |

End of templates/04-shared-state.md: 12 lines.
