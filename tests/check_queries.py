"""Check every query against the published schema, and that its page and status row exist.

This is a name check, not a KQL parser: it cannot prove that a query runs. It does not notice a
column used after a summarize or project has dropped it.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Columns copied from the Microsoft Learn pages linked in tests/queries.md.
TABLES = {
    "CopilotActivity": """ActorName ActorUserId ActorUserType AgentId AgentName AIModelName
        AIModelVersion AppHost AppIdentity ClientRegion LLMEventData LogVersion OrganizationId
        RecordId RecordType SourceSystem SrcIpAddr TenantId TimeGenerated Type Version
        Workload""",
    "CloudAppEvents": """Timestamp ActionType Application ApplicationId AppInstanceId
        AccountObjectId AccountId AccountDisplayName IsAdminOperation DeviceType OSPlatform
        IPAddress IsAnonymousProxy CountryCode City Isp UserAgent ActivityType ActivityObjects
        ObjectName ObjectType ObjectId ReportId AccountType IsExternalUser IsImpersonated IPTags
        IPCategory UserAgentTags RawEventData AdditionalFields LastSeenForUser UncommonForUser
        AuditSource SessionData OAuthAppId""",
}
# Properties inside the dynamic LLMEventData column, by the name of their parent.
PROPERTIES = {
    "LLMEventData": """AccessedResources AISystemPlugin AppHost Contexts Messages
        ModelTransparencyDetails Resource ThreadId""",
    "AccessedResources": """Action Id Name PolicyDetails SensitivityLabelId SiteUrl Status Type
        XPIADetected listItemUniqueId""",
    "AISystemPlugin": "Id Name Version",
    "Contexts": "Id Type",
    "Messages": "Id JailbreakDetected Size isPrompt",
    "ModelTransparencyDetails": "ModelName ModelProviderName ModelVersion",
}
KEYWORDS = """let where project extend summarize by order sort top take desc asc mv-expand and or not
    in between has contains startswith ago now bin count countif dcount min max max_of take_any
    make_set array_length round tostring tobool todouble toint isempty isnotempty iff datatable
    string lookup join kind leftouter inner on true false"""


def problems_in(kql: str) -> list[str]:
    """Return the names that are not defined by the schema or by an earlier step of the query."""
    code = re.sub(r"\"[^\"\n]*\"|'[^'\n]*'", "0", kql)
    code = re.sub(r"//.*", "", code)
    code = re.sub(r"\b\d+(\.\d+)?[smhd]?\b", "0", code)

    tables = [t for t in TABLES if re.search(rf"\b{t}\b", code)]
    if len(tables) != 1:
        return [f"expected one known table, found {tables or 'none'}"]

    known = set(KEYWORDS.split()) | set(TABLES[tables[0]].split()) | set(tables)
    parents = {name: name for name in PROPERTIES}
    found = []
    if re.search(r"\w\s*\[", code.replace("datatable", "")):
        found.append("bracket access is not checked, use dots")

    for step in re.split(r"[|;]", code):
        for parent, name in re.findall(r"\b(\w+)(?=\.(\w+))", step):
            if name not in PROPERTIES.get(parents.get(parent, ""), "").split():
                found.append(f"unknown property {parent}.{name}")
        for alias, name in re.findall(
            r"mv-expand\s+(\w+)\s*=\s*LLMEventData\.(\w+)", step
        ):
            parents[alias] = name
        step = re.sub(r"\.[A-Za-z_]\w*", "", step)
        # A name being assigned is new here. Every other name must already exist.
        assigned = r"\b[A-Za-z_]\w*\s*(?:=(?![=~])|:)"
        used = re.findall(r"[A-Za-z_][\w-]*", re.sub(assigned, " ", step))
        found += [f"unknown name {name}" for name in used if name not in known]
        known |= {name.rstrip("=: \n") for name in re.findall(assigned, step)}
    return found


def main() -> int:
    """Check every query file and print what is wrong."""
    status = (ROOT / "tests/queries.md").read_text(encoding="utf-8")
    nav = (ROOT / "docs/zensical.toml").read_text(encoding="utf-8")
    failures = []
    queries = sorted((ROOT / "queries").rglob("*.kql"))

    for query in queries:
        name = query.relative_to(ROOT / "queries").as_posix()
        page = name.replace(".kql", ".md")
        found = problems_in(query.read_text(encoding="utf-8"))
        source = ROOT / "queries" / page
        copy = ROOT / "docs/docs" / page
        if not source.exists():
            found.append("no page beside the query")
        elif not copy.exists() or copy.read_bytes() != source.read_bytes():
            found.append(f"docs/docs/{page} is missing or differs")
        if f'"{page}"' not in nav:
            found.append("not in docs/zensical.toml")
        if f"`{name}`" not in status:
            found.append("no row in tests/queries.md")
        failures += [f"{name}: {problem}" for problem in found]

    # Known-bad queries must fail, or the check proves nothing.
    for bad in (
        'AuditLogs | where OperationName == "CopilotInteraction"',
        "CopilotActivity | project Prompt",
        "CopilotActivity | project LLMEventData.Response",
        "CopilotActivity | project LLMEventData.SiteUrl",
        "CopilotActivity | project LLMEventData.Messages.Prompt",
        'CopilotActivity | project LLMEventData["Prompt"]',
        "CopilotActivity | where Prompt == 0 | extend Prompt = ActorName",
        "CopilotActivity | mv-expand M = LLMEventData.Messages | where M.SiteUrl == 0",
        "CloudAppEvents | summarize count() by AccountUpn = AccountUpn",
        "CloudAppEvents | summarize U = take_any(U) by AccountId | extend U = tostring(U)",
    ):
        if not problems_in(bad):
            failures.append(f"self-test: accepted a bad query: {bad!r}")

    print("\n".join(failures) or f"{len(queries)} queries match the schema")
    return 1 if failures or not queries else 0


if __name__ == "__main__":
    sys.exit(main())
