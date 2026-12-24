# Newly seen Copilot agents (hunting)

## Scenario

A new agent has appeared in the tenant. Most are harmless experiments, but each one is a new way to reach your data, so it is worth knowing who is using it.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot).

## Columns returned

`AgentKey` (the agent ID, or the name when there is no ID), `FirstSeen`, `Interactions`, `AgentNames`, `AppIdentities`, `Users`.

## Suggested time range

Ninety days, which the query sets itself. A shorter range in the portal makes old agents look new.

## Caveats

- "New" means not seen in the table before. For the first weeks after the connector is turned on, every agent will look new.
- If the table keeps less than 90 days, lower `History` to match, and expect rarely used agents to come back as new.
- If `AgentId` turns out to be a version, a new release of an old agent will also appear.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/hunting/copilot-new-agents.kql)
