# Query verification status

| Status      | Meaning                                                                                                                        |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Schema only | Every table, column and event property was checked against the Microsoft Learn pages listed below. The query has not been run. |
| Tenant      | Someone ran the query against real Copilot data and the results made sense.                                                    |

| Query                                      | Status      | Least certain part                                                                           |
| ------------------------------------------ | ----------- | -------------------------------------------------------------------------------------------- |
| `audit/copilot-interactions.kql`           | Schema only | None beyond the general note below.                                                          |
| `grounding/copilot-accessed-files.kql`     | Schema only | `Name`, `Status` and `SensitivityLabelId` come from the audit schema, not a Sentinel sample. |
| `hunting/high-frequency-copilot-users.kql` | Schema only | The `ActionType` value is assumed to match the audit operation name.                         |

## What the check rests on

- [`CopilotActivity` columns](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity). The page types `LLMEventData` as dynamic and does not list its contents.
- [`CopilotActivity` sample queries](https://learn.microsoft.com/azure/azure-monitor/reference/queries/copilotactivity). These show `Messages.Id`, `Messages.JailbreakDetected`, and `AccessedResources` with `SiteUrl`, `Action` and `Type`. The samples call the table `LLMActivity`. The table reference and the [connector list](https://learn.microsoft.com/azure/sentinel/sentinel-tables-connectors-reference) both say `CopilotActivity`, so the queries use that.
- [Copilot audit properties](https://learn.microsoft.com/purview/audit-copilot) and the [Copilot audit schema](https://learn.microsoft.com/office/office-365-management-api/copilot-schema), for every other property under `LLMEventData`. Property names are case-sensitive in KQL and the two pages disagree in places (`ID` and `Id`). The queries use the casing in the schema's sample records.
- [`CloudAppEvents` columns](https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table).

If a query returns nothing, look at a raw record first: `CopilotActivity | take 10 | project RecordType, LLMEventData`.
