# High-frequency Copilot users (hunting)

## Scenario

Someone is using Copilot far more than they normally do. It may be a busy week, or it may be a script or a stolen session pulling out data in bulk. This query compares each user's last 24 hours with their own average over the 29 days before.

## Data source

[`CloudAppEvents`](https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table) in Microsoft Defender XDR advanced hunting. It needs Defender for Cloud Apps with the Microsoft 365 connector on and **Microsoft 365 activities** selected. [Auditing must also be on](https://learn.microsoft.com/defender-cloud-apps/protect-office-365#prerequisites) in Microsoft Purview.

## Columns returned

`AccountDisplayName`, `AccountObjectId`, `TodayInteractions`, `BaselineDailyAvg`, `SpikeFactor`.

## Suggested time range

Thirty days, which the query sets itself. A shorter range in the portal cuts the baseline short and raises every factor.

## Tuning

| Setting           | Default | Effect                                                       |
| ----------------- | ------- | ------------------------------------------------------------ |
| `BaselineDays`    | 29      | Days averaged, not counting the last 24 hours.               |
| `MinInteractions` | 50      | Ignores users below this count today.                        |
| `MinSpikeFactor`  | 5.0     | Today's count over the daily average. Raise it to cut noise. |

## Caveats

- A user who is new to Copilot has no baseline, so only `MinInteractions` holds them back.
- The average counts every day in the window, including weekends. Weekday spikes look slightly larger than they are.
- `CloudAppEvents` has no user principal name column. Join `IdentityInfo` on `AccountObjectId` if you need one.
- The schema page does not list `ActionType` values. The query assumes the audit operation name, `CopilotInteraction`. If it returns nothing, run `CloudAppEvents | where ActionType has "Copilot" | summarize count() by ActionType, Application`.
- `Application` is left out of the filter because the Copilot name shown there has changed over time.

## Verification

Checked against the published schema only. It has not been run in a tenant.

[View the query](https://github.com/LukeEvansTech/copilot-kql-library/blob/main/queries/hunting/high-frequency-copilot-users.kql)
