#!/usr/bin/env python3
"""Build and check a DAK core data dictionary workbook (WHO template v2.1).

    python L2/scripts/data_dictionary.py init --domain TB --process A:Registration --process B:Screening \
        [--out "input/dictionary/TB DAK_core data dictionary.xlsx"]
    python L2/scripts/data_dictionary.py check WORKBOOK [--bpmn FILE ...] [--json]
    python L2/scripts/data_dictionary.py selftest

`init` writes an empty workbook with the template's tabs and exact header names.
`check` runs the mechanical part of author-data-dictionary's Definition of Done and
exits 1 if it finds an error. With --json it prints validationIssue objects
(schemas/common/validation-issue.schema.json).

Header names matter more than column order: smart-base's dd_extractor.py and
dak-data-dictionary.ts both find columns by header name, and a sheet counts as a
data sheet when it has both "Data element ID" and "Data element label" headers.
"""
import argparse, json, re, sys, tempfile, warnings, xml.etree.ElementTree as ET
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("python package 'openpyxl' is required: pip install openpyxl")

TEMPLATE = "https://github.com/WorldHealthOrganization/smart-ig-starter-kit/raw/main/input/images/DAK_core%20data%20dictionary_template_v2.1.xlsx"

# ---- header names, copied from the WHO v2.1 template ("ProcessID.Registration" and "HealthDomainAbbv.Common")
CORE = ["Activity ID*", "Activity name*", "Data element ID*", "Data element label*", "Description and definition*",
        "Data type*", "List to include this data element in", "Quantity subtype", "Calculation", "Validation condition",
        "Optionality*", "Explain conditionality", "Functional grouping of data elements",
        "Linkages to decision-support tables", "Linkages to scheduling logic tables", "Linkages to aggregate indicators"]
TERMINOLOGY = [
    "International Classification of Diseases 11th Revision (ICD-11) code*", "ICD-11 Uniform Resource Identifier (URI)",
    "ICD-11 code title", "ICD-11 relationship", "ICD-11\ncomments and considerations",
    "International Classification of Diseases 10th Revision (ICD-10)\ncode*", "ICD-10 code title", "ICD-10 relationship",
    "ICD-10\ncomments and considerations",
    "Logical Observation Identifiers Names and Codes (LOINC) version 2.73 code*", "LOINC version 2.73 long common name",
    "LOINC version 2.73 relationship", "LOINC version 2.73\ncomments and considerations",
    "International Classification of Health Interventions (ICHI) (Beta 3)\ncode*", "ICHI\nURI", "ICHI code title",
    "ICHI relationship", "ICHI\ncomments and considerations",
    "International Classification of Functioning, Disability and Health (ICF)\ncategory*", "ICF URI", "ICF category name",
    "ICF relationship", "ICF\ncomments and considerations",
    "Anatomical Therapeutic Chemical (ATC) code*", "ATC substance name", "ATC relationship", "ATC comments and considerations",
    "Systematized Nomenclature of Medicine Clinical Terms (SNOMED) Global Patient Set (GPS) code*",
    "SNOMED GPS preferred name", "SNOMED GPS\nrelationship", "SNOMED GPS\ncomments and considerations"]
HEADERS_PROCESS = CORE + ["Annotations"] + TERMINOLOGY
HEADERS_COMMON = CORE + ["Linkages to workflows", "Annotations"] + TERMINOLOGY

DATA_TYPES = {"Boolean", "String", "Date", "Time", "DateTime", "ID", "Quantity", "Signature", "Attachment",
              "List - select one", "List - select all that apply", "List value"}
LIST_TYPES = {"List - select one", "List - select all that apply"}
QUANTITY_SUBTYPES = {"Integer quantity", "Decimal quantity", "Duration"}
OPTIONALITY = {"R", "O", "C"}
RELATIONSHIPS = {"Related to", "Equivalent", "Source is narrower than target", "Source is broader than target"}


def norm(h):
    """Normalise a header the way smart-base does: case, whitespace, '*', trailing parenthetical."""
    h = re.sub(r"\s+", " ", str(h or "")).replace("*", "").strip().lower()
    return h

REQUIRED = [norm(h) for h in CORE if h.endswith("*")]          # cells that must be filled on every row
# A List value row inherits its activity and optionality from its list (the template leaves them blank).
REQUIRED_LIST_VALUE = [norm(h) for h in ("Data element ID", "Data element label", "Description and definition", "Data type")]
COL = {k: norm(k) for k in ("Activity ID", "Activity name", "Data element ID", "Data element label",
                            "Description and definition", "Data type", "List to include this data element in",
                            "Quantity subtype", "Optionality", "Explain conditionality")}


# ------------------------------------------------------------------ init
def init(domain, processes, out):
    wb = openpyxl.Workbook()
    cover = wb.active
    cover.title = "COVER"
    cover.append(["Title", "Data dictionary"])
    cover.append([])
    cover.append(["Tabs", "Description"])
    cover.append(["READ ME", "Describes how to read the data dictionary"])
    tabs = []
    for letter, name in processes:
        tabs.append((f"{domain}.{letter}.{name}", f"Data elements for the {name.lower()} workflow", HEADERS_PROCESS))
    tabs.append((f"{domain}.Common", "Common data elements collected across multiple workflows", HEADERS_COMMON))
    tabs.append((f"{domain}.Configuration", "Data elements related to population or site-specific characteristics", HEADERS_PROCESS))
    for title, desc, _ in tabs:
        cover.append([title, desc])
    cover.append(["References", "References cited in the data dictionary"])
    cover.append([])
    cover.append(["Template Version: Data Dictionary_Template V2.1"])
    readme = wb.create_sheet("READ ME")
    readme.append(["How to read this data dictionary: see the READ ME tab of the WHO template", TEMPLATE])
    for title, _, headers in tabs:
        ws = wb.create_sheet(title[:31])
        ws.append(headers)
    wb.create_sheet("References").append(["Reference number", "Reference", "Short name"])
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return out


# ------------------------------------------------------------------ check
def bpmn_activities(paths):
    """Ids and names of every flow node in the given BPMN files."""
    ids = {}
    for p in paths:
        root = ET.parse(p).getroot()
        for el in root.iter():
            tag = el.tag.rsplit("}", 1)[-1]
            if tag.endswith("Task") or tag in ("task", "subProcess", "callActivity"):
                if el.get("id"):
                    ids[el.get("id")] = el.get("name", "")
    return ids


def check(path, bpmn=()):
    issues = []
    def add(sev, loc, rule, msg):
        issues.append({"severity": sev, "location": loc, "rule": rule, "message": msg})

    warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    except Exception as e:  # noqa: BLE001
        add("error", str(path), "readable", f"cannot open workbook: {e}")
        return issues
    names = wb.sheetnames

    # COVER tab list
    cover_tabs = []
    if "COVER" not in names:
        add("error", "COVER", "cover", "no COVER sheet: dd_extractor takes the tab list from it")
    else:
        rows = list(wb["COVER"].iter_rows(values_only=True))
        start = col = None
        for i, r in enumerate(rows):
            for j, c in enumerate(r or ()):
                if str(c or "").strip() == "Tabs":
                    start, col = i, j
                    break
            if start is not None:
                break
        if start is None:
            add("error", "COVER", "cover", "COVER has no 'Tabs' table")
        else:
            for r in rows[start + 1:]:
                v = str(r[col] if r and col < len(r) and r[col] is not None else "").strip()
                if not v or v.startswith("Template Version"):
                    if not v and cover_tabs: break
                    continue
                cover_tabs.append(v)
        for t in cover_tabs:
            if t not in names:
                add("error", f"COVER", "cover", f"COVER lists tab '{t}', which does not exist")

    activities = bpmn_activities(bpmn) if bpmn else None
    seen_ids, data_sheets = {}, []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hdr_i = next((i for i, r in enumerate(rows[:3]) if r and {COL["Data element ID"], COL["Data element label"]} <= {norm(c) for c in r}), None)
        if hdr_i is None:
            continue
        data_sheets.append(ws.title)
        if cover_tabs and ws.title not in cover_tabs:
            add("error", ws.title, "cover", "data sheet is not listed on COVER, so dd_extractor will not read it")
        headers = [norm(c) for c in rows[hdr_i]]
        idx = {h: i for i, h in enumerate(headers) if h}
        for h in REQUIRED + [COL["List to include this data element in"], COL["Quantity subtype"], COL["Explain conditionality"]]:
            if h not in idx:
                add("error", ws.title, "headers", f"missing column '{h}' (header names must match the v2.1 template)")
        if any(h not in idx for h in REQUIRED):
            continue
        get = lambda r, k: str(r[idx[k]]).strip() if idx.get(k) is not None and idx[k] < len(r) and r[idx[k]] is not None else ""
        is_common, is_config = ws.title.endswith(".Common"), ws.title.endswith(".Configuration")
        lists, rows_out = set(), []
        for n, r in enumerate(rows[hdr_i + 1:], start=hdr_i + 2):
            if not r or not any(c not in (None, "") for c in r):
                continue
            deid = get(r, COL["Data element ID"])
            if not deid and not get(r, COL["Data type"]):
                continue  # a section heading row such as "Population characteristics"
            rows_out.append((n, r))
            if get(r, COL["Data type"]) in LIST_TYPES:
                lists.add(get(r, COL["Data element label"]))
        for n, r in rows_out:
            loc = f"{ws.title}!{n}"
            in_list = get(r, COL["Data type"]) == "List value" or bool(get(r, COL["List to include this data element in"]))
            for h in (REQUIRED_LIST_VALUE if in_list else REQUIRED):
                if not get(r, h):
                    add("error", loc, "required", f"'{h}' is empty")
            deid, act, dtype = get(r, COL["Data element ID"]), get(r, COL["Activity ID"]), get(r, COL["Data type"])
            if deid:
                if is_common:
                    ok = re.fullmatch(r"[A-Za-z0-9]+\.Comm\.DE\.?\d+", deid)
                elif is_config:
                    ok = re.fullmatch(r"[A-Za-z0-9]+\.Config\.DE\.?\d+", deid)
                else:
                    ok = re.fullmatch(r"[A-Za-z0-9]+\.[A-Z]+\d+\.DE\.?\d+", deid) and (not act or re.match(re.escape(act) + r"\.DE", deid))
                if not ok:
                    add("error", loc, "id-notation", f"Data element ID '{deid}' does not follow the template notation"
                        + ("" if is_common or is_config else f" '<Activity ID>.DE.<n>' for activity '{act}'"))
                if deid in seen_ids:
                    add("error", loc, "id-unique", f"Data element ID '{deid}' already used at {seen_ids[deid]}")
                seen_ids.setdefault(deid, loc)
            if dtype and dtype not in DATA_TYPES:
                add("error", loc, "data-type", f"Data type '{dtype}' is not one of the template's types")
            sub = get(r, COL["Quantity subtype"])
            if dtype == "Quantity" and sub not in QUANTITY_SUBTYPES:
                add("error", loc, "quantity-subtype", f"Quantity needs a subtype ({', '.join(sorted(QUANTITY_SUBTYPES))}), got '{sub}'")
            if dtype != "Quantity" and sub:
                add("warning", loc, "quantity-subtype", f"Quantity subtype '{sub}' on a {dtype} element")
            parent = get(r, COL["List to include this data element in"])
            if parent and parent not in lists:
                add("error", loc, "list-value", f"'List to include this data element in' points to '{parent}', which is not a List element on this sheet")
            if dtype == "List value" and not parent:
                add("error", loc, "list-value", "List value without 'List to include this data element in'")
            opt = get(r, COL["Optionality"])
            if not in_list or opt:
                if opt and opt not in OPTIONALITY:
                    add("error", loc, "optionality", f"Optionality '{opt}' must be R, O or C")
                if opt == "C" and not get(r, COL["Explain conditionality"]):
                    add("error", loc, "conditionality", "Optionality C without 'Explain conditionality'")
            if activities is not None and act and not is_config and act not in activities:
                add("error", loc, "activity-id", f"Activity ID '{act}' is not an activity in the given BPMN")
            for h, i in idx.items():
                if h.endswith("relationship") and i < len(r) and r[i] not in (None, "") and str(r[i]).strip() not in RELATIONSHIPS:
                    add("error", loc, "relationship", f"'{h}' value '{r[i]}' is not one of {sorted(RELATIONSHIPS)}")
        if not rows_out and not (is_common or is_config):
            add("warning", ws.title, "empty", "process tab has no data elements")
    if not data_sheets:
        add("error", str(path), "data-sheets", "no sheet has both 'Data element ID' and 'Data element label' headers")
    return issues


# ------------------------------------------------------------------ read
def read_rows(path):
    """Data rows of every data sheet, for tools that build on the dictionary (e.g. L3 logical models).

    Returns (tabs, rows): tabs maps each data sheet name to its COVER description (or ""), in
    workbook order; rows is a list of dicts keyed by normalised header, plus "_sheet" and "_row".
    Section-heading rows (no Data element ID and no Data type) are skipped.
    """
    warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    desc = {}
    if "COVER" in wb.sheetnames:
        for r in wb["COVER"].iter_rows(values_only=True):
            cells = [str(c).strip() if c is not None else "" for c in (r or ())]
            for j, c in enumerate(cells[:-1]):
                if c in wb.sheetnames and cells[j + 1]:
                    desc.setdefault(c, cells[j + 1])
    tabs, out = {}, []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hdr_i = next((i for i, r in enumerate(rows[:3]) if r and {COL["Data element ID"], COL["Data element label"]} <= {norm(c) for c in r}), None)
        if hdr_i is None:
            continue
        tabs[ws.title] = desc.get(ws.title, "")
        hdr = [norm(c) for c in rows[hdr_i]]
        for n, r in enumerate(rows[hdr_i + 1:], start=hdr_i + 2):
            d = {h: (str(v).strip() if v is not None else "") for h, v in zip(hdr, r or ()) if h}
            if not d.get(COL["Data element ID"]) and not d.get(COL["Data type"]):
                continue
            d["_sheet"], d["_row"] = ws.title, n
            out.append(d)
    return tabs, out


# ------------------------------------------------------------------ selftest
def _fill(path, rows_by_sheet):
    wb = openpyxl.load_workbook(path)
    for sheet, rows in rows_by_sheet.items():
        ws = wb[sheet]
        hdr = [norm(c.value) for c in ws[1]]
        for row in rows:
            line = [None] * len(hdr)
            for k, v in row.items():
                line[hdr.index(norm(k))] = v
            ws.append(line)
    wb.save(path)

def selftest():
    bpmn = """<?xml version="1.0"?><definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL"><process id="TB.A">
    <userTask id="TB.A1" name="Register client"/><userTask id="TB.A2" name="Record HIV status"/></process></definitions>"""
    good = {"TB.A.Registration": [
        {"Activity ID": "TB.A1", "Activity name": "Register client", "Data element ID": "TB.A1.DE.1", "Data element label": "Date of birth",
         "Description and definition": "The client's date of birth", "Data type": "Date", "Optionality": "R"},
        {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.1", "Data element label": "HIV status",
         "Description and definition": "The client's HIV status", "Data type": "List - select one", "Optionality": "R"},
        {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.2", "Data element label": "HIV positive",
         "Description and definition": "Client is HIV positive", "Data type": "List value", "List to include this data element in": "HIV status"},
        {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.3", "Data element label": "Date of HIV test",
         "Description and definition": "Date of the most recent HIV test", "Data type": "Date", "Optionality": "C",
         "Explain conditionality": "Required if HIV status is known"},
        {"Activity ID": "TB.A1", "Activity name": "Register client", "Data element ID": "TB.A1.DE.2", "Data element label": "Body weight (kg)",
         "Description and definition": "Weight in kilograms", "Data type": "Quantity", "Quantity subtype": "Decimal quantity", "Optionality": "O",
         "LOINC version 2.73 relationship": "Equivalent"}]}
    breaks = {
        "id-unique": {"Data element ID": "TB.A1.DE.1"},
        "list-value": {"Data type": "List value", "List to include this data element in": "No such list"},
        "conditionality": {"Optionality": "C"},
        "activity-id": {"Activity ID": "TB.A9", "Data element ID": "TB.A9.DE.1"},
        "quantity-subtype": {"Data type": "Quantity"},
    }
    base = {"Activity ID": "TB.A1", "Activity name": "Register client", "Data element ID": "TB.A1.DE.9", "Data element label": "Extra",
            "Description and definition": "Extra element", "Data type": "String", "Optionality": "O"}
    failures = []
    with tempfile.TemporaryDirectory() as d:
        b = Path(d, "tb.bpmn"); b.write_text(bpmn)
        p = init("TB", [("A", "Registration")], Path(d, "good.xlsx"))
        _fill(p, good)
        errs = [i for i in check(p, [b]) if i["severity"] == "error"]
        if errs:
            failures.append(f"valid workbook reported errors: {errs}")
        for rule, change in breaks.items():
            q = init("TB", [("A", "Registration")], Path(d, f"{rule}.xlsx"))
            _fill(q, {"TB.A.Registration": good["TB.A.Registration"] + [{**base, **change}]})
            if not any(i["rule"] == rule and i["severity"] == "error" for i in check(q, [b])):
                failures.append(f"break '{rule}' was not reported")
    for f in failures:
        print("FAIL", f)
    print("selftest:", "FAILED" if failures else f"passed (1 valid workbook, {len(breaks)} breaks detected)")
    return 1 if failures else 0


# ------------------------------------------------------------------ cli
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("init", help="write an empty v2.1 workbook")
    a.add_argument("--domain", required=True, help="health domain abbreviation, e.g. TB")
    a.add_argument("--process", action="append", required=True, metavar="LETTER:Name", help="e.g. A:Registration (repeat)")
    a.add_argument("--out")
    c = sub.add_parser("check", help="check a workbook against the mechanical Definition of Done")
    c.add_argument("workbook")
    c.add_argument("--bpmn", nargs="*", default=[], help="BPMN files whose activity ids the Activity ID column must use")
    c.add_argument("--json", action="store_true")
    sub.add_parser("selftest")
    args = ap.parse_args()
    if args.cmd == "init":
        procs = [tuple(p.split(":", 1)) for p in args.process]
        out = init(args.domain, procs, args.out or f"input/dictionary/{args.domain} DAK_core data dictionary.xlsx")
        print(out)
    elif args.cmd == "check":
        issues = check(args.workbook, args.bpmn)
        if args.json:
            print(json.dumps(issues, indent=2, ensure_ascii=False))
        else:
            for i in issues:
                print(f"{i['severity'].upper():8} {i['location']}  [{i['rule']}] {i['message']}")
            e = sum(i["severity"] == "error" for i in issues)
            print(f"{e} error(s), {len(issues) - e} other finding(s)")
        sys.stdout.flush()
        sys.exit(1 if any(i["severity"] == "error" for i in issues) else 0)
    else:
        sys.exit(selftest())

if __name__ == "__main__":
    main()
