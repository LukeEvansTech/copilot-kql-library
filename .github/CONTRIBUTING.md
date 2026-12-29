# Contributing

Thanks for helping with copilot-kql-library. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Reporting a problem

Open an issue with the query name, the portal you ran it in, and the error or the result you expected. Remove anything that identifies a person, a file or your tenant first.

If you ran a query in a live tenant and it worked, please say so. That is the evidence this library lacks.

## Adding or changing a query

Each query needs:

1. A `.kql` file under `queries/audit/`, `queries/hunting/` or `queries/grounding/`.
2. A `.md` file with the same name covering the scenario, data source, columns returned, suggested time range and caveats. Link the Microsoft Learn page for the table.
3. An identical copy of that page under `docs/docs/`, and an entry in `docs/zensical.toml`.
4. A row in `tests/queries.md` saying whether you ran it in a tenant or checked it against the schema only.

Then run the check. It needs Python 3.9 or later and nothing else:

```shell
python3 tests/check_queries.py
```

The same check runs on every pull request.

It fails on a table, column or event property that is not in the published schema, and on a missing page or status row. It knows only the columns, properties and KQL words listed at the top of the script. If it rejects a name that Microsoft Learn documents, add the name there. It does not parse KQL, so it cannot prove that a query runs.

## Licensing

Contributions are released under the [MIT licence](../LICENSE).
