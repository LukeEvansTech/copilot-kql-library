# Jailbreak attempts with a resource read (hunting)

## Scenario

Among flagged prompts, start with those where Copilot also read something in the same interaction. This query lists each file, message or other resource read alongside a flagged prompt.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). It combines [`JailbreakDetected` and `AccessedResources`](https://learn.microsoft.com/purview/audit-copilot) from the same record.

## Columns returned

`TimeGenerated`, `ActorName`, `AppHost`, `AgentName`, `SrcIpAddr`, `ResourceUrl`, `ResourceName`, `ResourceType`, `SensitivityLabelId`, `RecordId`.

## Suggested time range

Thirty days.

## Caveats

- Copilot only opens what the user can already open, so a row here is not proof of a leak.
- It looks inside one record. A flagged prompt followed by a clean one that reads files will not match.
- Reads marked as failed are left out, and so is anything Copilot created or changed.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/hunting/copilot-jailbreak-with-file-access.kql)
