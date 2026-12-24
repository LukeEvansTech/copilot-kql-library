# Copilot admin changes (audit)

## Scenario

Someone added a plugin, changed a promptbook or altered a Copilot setting. This is the record to check after an unexpected change in behaviour, or to review against your change records.

## Data source

[`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) in a Microsoft Sentinel workspace, filled by the [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot). The record types come from the [audit API schema](https://learn.microsoft.com/office/office-365-management-api/office-365-management-activity-api-schema#auditlogrecordtype).

## Columns returned

`TimeGenerated`, `RecordType`, `ActorName`, `ActorUserType`, `Workload`, `SrcIpAddr`, `ChangedResource`, `RecordId`.

## Suggested time range

Thirty days.

## Caveats

- The record type says what kind of thing changed. Read `ChangedResource` for the detail, which differs between record types.
- Agent changes made in Copilot Studio are not among these record types.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/audit/copilot-admin-changes.kql)
