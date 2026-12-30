# Copilot accessed files (grounding)

## Scenario

Copilot answers from the files, mail and chats the prompting user can already open. This query ranks the files and sites it read, so you can see which ones feed the most answers and for how many people.

Use it to find unexpectedly popular sources, and to pick which sites to review first for oversharing.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query expands [`AccessedResources`](https://learn.microsoft.com/purview/audit-copilot).

## Columns returned

`ResourceUrl`, `ResourceName`, `ResourceId`, `ResourceType`, `SensitivityLabelId`, `AccessCount`, `DistinctUsers`, `LastSeen`.

## Suggested time range

Seven days.

## Caveats

- Only reads count. Files Copilot created or changed are left out, and so are reads marked as failed.
- Rows without a `SiteUrl` are dropped, which leaves out resources such as mail that have no address to report.
- Files with the same name in different folders of a site get a row each, because `ResourceId` differs. Records without an ID are grouped by address, name and type (and label), so such files can still share a row with an empty `ResourceId`.
- `ResourceType` is usually a file extension such as `docx`. For content outside SharePoint it describes the resource instead.
- `SensitivityLabelId` is a GUID. Translate it with [`Get-Label`](https://learn.microsoft.com/powershell/module/exchangepowershell/get-label) in Security & Compliance PowerShell. It is empty when the record carries no label.
- A high count means a file is used often. It does not show that the file is overshared.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/grounding/copilot-accessed-files.kql)
