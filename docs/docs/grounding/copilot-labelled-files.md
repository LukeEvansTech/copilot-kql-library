# Labelled files read by Copilot (grounding)

## Scenario

You want to know who is using Copilot on labelled content, and which labels. Use it to spot someone working through far more confidential files than their job needs.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query reads [`SensitivityLabelId`](https://learn.microsoft.com/purview/audit-copilot) on each accessed resource.

## Columns returned

`LabelName`, `SensitivityLabelId`, `ActorName`, `Reads`, `Files`, `SampleFiles`, `LastSeen`.

## Suggested time range

Seven days.

## Caveats

- The record holds label IDs only. Fill in `LabelNames` from [`Get-Label`](https://learn.microsoft.com/powershell/module/exchangepowershell/get-label) in Security & Compliance PowerShell. Unlisted labels still appear, with an empty name.
- To watch one label, add `| where LabelName == "Highly Confidential"` before the final `project`.
- `Files` also counts labelled mail and other items. It is an estimate, because `dcount` is approximate on large sets.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/grounding/copilot-labelled-files.kql)
