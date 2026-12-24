# Copilot answers that used the web (grounding)

## Scenario

With web search on, Copilot can send a search to Bing while answering. This query shows who that happens for, and how often the same interaction also involved files, mail or other resources.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). An [`AISystemPlugin` ID of `BingWebSearch`](https://learn.microsoft.com/purview/audit-copilot#identifying-if-copilot-accessed-the-web) marks web use.

## Columns returned

`ActorName`, `ActorUserId`, `AppHost`, `WebInteractions`, `WithOtherResources`, `LastSeen`.

## Suggested time range

Seven days.

## Caveats

- The published schema shows no field for the search terms. Microsoft describes [how to see them](https://learn.microsoft.com/copilot/plan/manage-public-web-access#web-search).
- `WithOtherResources` counts interactions that touched any resource, including failed attempts. It does not show that work data was sent to the web.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/grounding/copilot-web-grounding.kql)
