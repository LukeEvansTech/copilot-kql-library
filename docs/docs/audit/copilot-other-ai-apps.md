# Other AI app use (audit)

## Scenario

People also use third-party AI apps and ones your organisation built. This query counts that use, split by whether the app is registered in your organisation.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). [`ConnectedAIAppInteraction`](https://learn.microsoft.com/purview/audit-copilot) covers custom-built and third-party apps registered in your organisation. `AIAppInteraction` covers third-party apps that are not.

## Columns returned

`RecordType`, `AppIdentity`, `ActorName`, `ActorUserId`, `Interactions`, `FirstSeen`, `LastSeen`.

## Suggested time range

Thirty days.

## Caveats

- `AIAppInteraction` records, and some `ConnectedAIAppInteraction` records, need [pay-as-you-go billing](https://learn.microsoft.com/purview/purview-billing-models) in Microsoft Purview.
- No rows does not mean no use. It can also mean the records are not switched on.
- Learn does not say whether the Sentinel connector passes these record types on. If the query is empty, search for them in the Purview portal before you draw a conclusion.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/audit/copilot-other-ai-apps.kql)
