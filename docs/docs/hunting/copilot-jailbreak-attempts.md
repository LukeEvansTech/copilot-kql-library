# Copilot jailbreak attempts (hunting)

## Scenario

A user tries to talk Copilot out of its rules. Microsoft marks a prompt it reads as a jailbreak attempt, and this query groups the marked prompts by user.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query reads [`JailbreakDetected`](https://learn.microsoft.com/purview/audit-copilot) on each message.

## Columns returned

`ActorName`, `ActorUserId`, `FlaggedPrompts`, `FirstFlagged`, `LastFlagged`, `Apps`, `Agents`, `SourceIPs`, `RecordIds`.

## Suggested time range

Seven days.

## Caveats

- The flag means an attempt was detected. It does not say whether it worked.
- One flag can be curiosity or a false alarm. Repeated flags, or flags from a new IP address, deserve a look first.
- The prompt text is not in the record. Use the `RecordIds` and times to find it in DSPM for AI or Content Search.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/hunting/copilot-jailbreak-attempts.kql)
