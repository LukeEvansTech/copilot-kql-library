# Prompt injection in Copilot sources (hunting)

## Scenario

An attacker hides instructions in a document or email, and Copilot reads them while answering someone else. Microsoft calls this a cross-prompt injection attack (XPIA). This query lists the sources in which one was detected.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query reads [`XPIADetected`](https://learn.microsoft.com/purview/audit-copilot) on each accessed resource.

## Columns returned

`ResourceUrl`, `ResourceName`, `ResourceId`, `ResourceType`, `Detections`, `Users`, `FirstDetected`, `LastDetected`, `RecordIds`.

## Suggested time range

Thirty days, because the source file can sit unnoticed for weeks.

## Caveats

- The users listed are the people who asked the question. They are more likely targets than attackers.
- Start with the resource: who created it, who shared it, and who else can open it.
- Mail and chat sources may have no URL. Use `ResourceId` for those.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/hunting/copilot-prompt-injection.kql)
