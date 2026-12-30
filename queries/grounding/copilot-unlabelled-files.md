# Unlabelled files read by Copilot (grounding)

## Scenario

Labels only help Copilot respect your rules if the files have them. This query ranks the unlabelled files Copilot reads for the most people, which is a sensible order for labelling them.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query looks for an empty [`SensitivityLabelId`](https://learn.microsoft.com/purview/audit-copilot).

## Columns returned

`ResourceUrl`, `ResourceName`, `ResourceId`, `ResourceType`, `Reads`, `Users`, `LastSeen`.

## Suggested time range

Seven days.

## Caveats

- An empty label ID means the record carries none. Check a few files by hand before you treat the list as fact.
- Files with the same name in different folders of a site get a row each, because `ResourceId` differs. Records without an ID are grouped by address, name and type, so such files can still share a row with an empty `ResourceId`.
- Some rows are sites or pages, which do not take a file label. Filter on `ResourceType` to leave them out.
- It covers only what Copilot read. Unlabelled files it never touched do not appear.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/grounding/copilot-unlabelled-files.kql)
