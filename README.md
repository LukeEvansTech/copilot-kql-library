# copilot-kql-library

KQL queries for auditing and hunting Microsoft Copilot activity in Microsoft Sentinel and Microsoft Defender XDR.

Each query has a Markdown page beside it covering the scenario, the table it reads, the columns it returns and what it cannot tell you.

> **None of these queries has been run in a live tenant.** Every table and column is checked against Microsoft's published schema, and [`tests/queries.md`](tests/queries.md) records the status of each one. Test a query on your own data before you rely on it or alert on it.

## Categories

| Folder               | What's in it                                                         | Table                               |
| -------------------- | -------------------------------------------------------------------- | ----------------------------------- |
| `queries/audit/`     | Who used Copilot, agents and other AI apps, and what admins changed. | `CopilotActivity`                   |
| `queries/hunting/`   | Jailbreak attempts, prompt injection, new agents and unusual use.    | `CopilotActivity`, `CloudAppEvents` |
| `queries/grounding/` | The files, sites and web searches behind Copilot's answers.          | `CopilotActivity`                   |

## Running queries

| Table                                                                                                 | Where to run it                                                                                                                              | What fills it                                                                                                                                                                                                      |
| ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [`CopilotActivity`](https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity) | A Microsoft Sentinel workspace: **Logs** in the Azure portal, or **Advanced hunting** in the Defender portal once the workspace is connected | The [Microsoft Copilot data connector](https://learn.microsoft.com/azure/sentinel/data-connectors-reference#microsoft-copilot)                                                                                     |
| [`CloudAppEvents`](https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table)    | [Advanced hunting](https://security.microsoft.com/v2/advanced-hunting) in the Defender portal                                                | Defender for Cloud Apps, with its [Microsoft 365 connector](https://learn.microsoft.com/defender-cloud-apps/protect-office-365) on and **Microsoft 365 activities** selected, and auditing on in Microsoft Purview |

The audit search in the [Microsoft Purview portal](https://purview.microsoft.com) does not take KQL. It [filters by date, user, activity and record type](https://learn.microsoft.com/purview/audit-search).

`AuditLogs` is the [Microsoft Entra ID audit table](https://learn.microsoft.com/azure/azure-monitor/reference/tables/auditlogs) and holds no Copilot interactions.

## Prompt and response text

No table here holds the text of a prompt or a reply. Copilot audit records carry [message IDs only](https://learn.microsoft.com/purview/audit-copilot). To read the text, use [Content Search or the activity explorer in DSPM for AI](https://learn.microsoft.com/purview/audit-log-activities#microsoft-365-copilot-admin-activities).

## Contributing

Pull requests are welcome. See [CONTRIBUTING](.github/CONTRIBUTING.md) for what each query needs.

## Licence

[MIT](LICENSE).
