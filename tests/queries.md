# Query verification status

| Status      | Meaning                                                                                                                        |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Schema only | Every table, column and event property was checked against the Microsoft Learn pages listed below. The query has not been run. |
| Tenant      | Someone ran the query against real Copilot data and the results made sense.                                                    |

| Query                                            | Status      | Least certain part                                                                                                      |
| ------------------------------------------------ | ----------- | ----------------------------------------------------------------------------------------------------------------------- |
| `audit/copilot-admin-changes.kql`                | Schema only | Only the plugin and promptbook record types appear in a Sentinel sample. `ChangedResource` may be empty for the others. |
| `audit/copilot-agent-usage.kql`                  | Schema only | Microsoft's two pages describe `AgentId` differently.                                                                   |
| `audit/copilot-interactions.kql`                 | Schema only | None beyond the general note below.                                                                                     |
| `audit/copilot-other-ai-apps.kql`                | Schema only | Whether the connector sends these record types to `CopilotActivity` is not documented.                                  |
| `hunting/copilot-jailbreak-attempts.kql`         | Schema only | None beyond the general note below. A Sentinel sample uses the same path.                                               |
| `hunting/copilot-jailbreak-with-file-access.kql` | Schema only | `Name`, `Status` and `SensitivityLabelId` come from the audit schema, not a Sentinel sample.                            |
| `hunting/copilot-new-agents.kql`                 | Schema only | Microsoft's two pages describe `AgentId` differently.                                                                   |
| `hunting/copilot-prompt-injection.kql`           | Schema only | `XPIADetected` comes from the audit reference and is in no sample record.                                               |
| `hunting/high-frequency-copilot-users.kql`       | Schema only | The `ActionType` value is assumed to match the audit operation name.                                                    |
| `grounding/copilot-accessed-files.kql`           | Schema only | `Name`, `Status` and `SensitivityLabelId` come from the audit schema, not a Sentinel sample.                            |
| `grounding/copilot-blocked-resources.kql`        | Schema only | `PolicyDetails` and `Status` come from the audit reference and are in no sample record.                                 |
| `grounding/copilot-labelled-files.kql`           | Schema only | `Id`, `Name`, `Status` and `SensitivityLabelId` come from the audit schema, not a Sentinel sample.                      |
| `grounding/copilot-unlabelled-files.kql`         | Schema only | That an empty `SensitivityLabelId` means an unlabelled file is an inference.                                            |
| `grounding/copilot-web-grounding.kql`            | Schema only | `AISystemPlugin` is in the audit schema and its sample record, not a Sentinel sample.                                   |

## What the check rests on

- [`CopilotActivity` columns](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity). The page types `LLMEventData` as dynamic and does not list its contents.
- [`CopilotActivity` sample queries](https://learn.microsoft.com/azure/azure-monitor/reference/queries/copilotactivity). These show `Messages.Id`, `Messages.JailbreakDetected`, and `AccessedResources` with `SiteUrl`, `Action` and `Type`. The samples call the table `LLMActivity`. The table reference and the [connector list](https://learn.microsoft.com/azure/sentinel/sentinel-tables-connectors-reference) both say `CopilotActivity`, so the queries use that.
- [Copilot audit properties](https://learn.microsoft.com/purview/audit-copilot) and the [Copilot audit schema](https://learn.microsoft.com/office/office-365-management-api/copilot-schema), for every other property under `LLMEventData`. Property names are case-sensitive in KQL and the two pages disagree in places (`ID` and `Id`). The queries use the casing in the schema's sample records.
- [`CloudAppEvents` columns](https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table).

If a query returns nothing, look at a raw record first: `CopilotActivity | take 10 | project RecordType, LLMEventData`.
