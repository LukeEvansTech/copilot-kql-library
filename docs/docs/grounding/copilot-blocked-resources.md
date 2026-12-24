# Resources Copilot was refused (grounding)

## Scenario

You set up a data loss prevention policy for Copilot and want to see it working, or a user says Copilot will not use a file. This query lists what was blocked, restricted or failed, and the policy involved.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The query reads [`PolicyDetails` and `Status`](https://learn.microsoft.com/purview/audit-copilot) on each accessed resource.

## Columns returned

`TimeGenerated`, `ActorName`, `AppHost`, `ResourceUrl`, `ResourceName`, `SensitivityLabelId`, `Status`, `HasPolicy`, `PolicyDetails`, `RecordId`.

## Suggested time range

Thirty days.

## Caveats

- `HasPolicy` separates a policy decision from an ordinary failure, such as a file that has moved.
- No rows does not prove that a policy works. Test it with a file it should block.
- Many rows for one user may mean a policy is too tight, or that they keep trying.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/grounding/copilot-blocked-resources.kql)
