# 10.1 Security levels (chosen at the end of building)

Purpose: the security levels and what each one adds.

Every level: the actual-access check, the privacy and training settings, the user's sensitivity choice (10.2) after one risk line, a stated check frequency and a usage note (what this level asks of the user day to day, in one line). A dedicated agent storage account is offered as optional hardening at any level, never a requirement.
- **Basic:** two-factor login or a passkey (pushed hard, with a reminder), a strong unique password (the user confirms; the agent can't check), the pack in one folder, and no secrets in it.
- **Strong (pre-selected):** Basic, plus offline recovery codes, a connected-apps review, sign-in alerts, and folder-only access where possible.
- **Strict:** Strong, plus a hardware key paired with tested recovery codes, a periodic access-review reminder, a firmer names-only recommendation for truly sensitive data, and the full checks (10.4). Folder-only access is recommended wherever the provider allows it. A platform that can neither limit access to the pack folder nor ask before sending something outside is a weaker setup, not supported for Strict. A dedicated account is optional hardening at any level.

End of references/safety/10-1-security-levels.md: 10 lines.
