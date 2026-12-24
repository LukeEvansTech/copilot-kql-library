# Copilot agent usage (audit)

## Scenario

You want an inventory of the agents in real use: which ones, by how many people, and in which apps. Compare it with the agents you have approved.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). [`AgentId` and `AgentName`](https://learn.microsoft.com/purview/audit-copilot) are filled when an agent took part.

## Columns returned

`AgentId`, `AgentName`, `AppIdentity`, `Interactions`, `Users`, `Apps`, `FirstSeen`, `LastSeen`.

## Suggested time range

Thirty days.

## Caveats

- It shows agents that were used. An agent nobody has opened will not appear.
- The audit reference calls `AgentId` a unique identifier, while the table reference describes it as a version. If it turns out to be a version, one agent will take several rows.
- `AppIdentity` for a Copilot Studio agent looks like `Copilot.Studio.<app ID>`.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/audit/copilot-agent-usage.kql)
