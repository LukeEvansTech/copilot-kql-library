# copilot-kql-library

KQL queries for auditing and hunting Microsoft Copilot activity.

None of them has been run in a live tenant. Every table and column is checked against Microsoft's published schema, and the [status list](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/tests/queries.md) covers each query. Test a query on your own data before you rely on it.

## What's here

- **Audit queries**: who used Copilot, agents and other AI apps, and what admins changed.
- **Hunting queries**: jailbreak attempts, prompt injection, new agents and unusual use.
- **Grounding queries**: the files, sites and web searches behind Copilot's answers.

The `.kql` files are in [`queries/`](https://github.com/LukeEvansTech/copilot-kql-library/tree/main/queries) on GitHub.

## Where to run them

| Table             | Where to run it                                                                                                                              | What fills it                                           |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| `CopilotActivity` | A Microsoft Sentinel workspace: **Logs** in the Azure portal, or **Advanced hunting** in the Defender portal once the workspace is connected | The Microsoft Copilot data connector                    |
| `CloudAppEvents`  | [Advanced hunting](https://security.microsoft.com/v2/advanced-hunting) in the Defender portal                                                | Defender for Cloud Apps and its Microsoft 365 connector |

The audit search in the Microsoft Purview portal does not take KQL, so these queries will not run there.
