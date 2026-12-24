# Copilot interactions (audit)

## Scenario

You need a record of who used Copilot, when, in which app, and how much organisational data it read. This suits adoption reviews and the first pass of an incident timeline.

It does not show what the user asked or what Copilot replied. The audit record carries [message IDs, not message text](https://learn.microsoft.com/purview/audit-copilot). To read the text, use [Content Search or the activity explorer in DSPM for AI](https://learn.microsoft.com/purview/audit-log-activities#microsoft-365-copilot-admin-activities).

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot).

## Columns returned

`TimeGenerated`, `ActorName`, `AppHost`, `AppIdentity`, `AgentName`, `MessageCount`, `AccessedResourceCount`, `SrcIpAddr`, `RecordId`.

## Suggested time range

Seven days. Widen it for an investigation, up to the retention set on the table.

## Caveats

- One record usually holds a prompt and its responses, so `MessageCount` is normally 2 or more.
- `CopilotInteraction` covers Microsoft 365 Copilot, Security Copilot and Copilot Studio apps, among others. Filter on `AppIdentity` to narrow it. Facilitator in Teams is logged as `TeamCopilotInteraction` and is not included.
- The table only holds what arrived after the connector was turned on. Earlier events stay in the Purview audit log, where Copilot records are [kept for 180 days by default](https://learn.microsoft.com/purview/audit-log-retention-policies).

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/audit/copilot-interactions.kql)
