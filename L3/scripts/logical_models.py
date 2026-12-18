#!/usr/bin/env python3
"""Draft and check FHIR logical models (FSH) from a WHO DAK core data dictionary (template v2.1).

Used by the smart-skills `author-logical-models` skill. Follows the starter-kit SOP
`l3_logicalmodels.md`: one logical model per dictionary tab, one element per data element,
element id = camelCase label, short = label, definition = description, the WHO data element ID
kept as `^code`, list answers bound to a ValueSet, cardinality from R/O/C, no `^version`.

  logical_models.py draft WORKBOOK --ig DIR [--codesystem NAME] [--binding required|extensible|preferred]
  logical_models.py check --ig DIR --dictionary WORKBOOK [--json]
  logical_models.py selftest [--emit DIR]

`draft` refuses a dictionary that `data_dictionary.py check` rejects, never overwrites an existing
model file, reuses ValueSets and the concepts CodeSystem already in the IG, and drafts the missing
ones with `^status = #draft` and a "refine with author-value-sets / author-code-systems" comment.
`check` reads the FSH line by line (no SUSHI needed) and prints validationIssue objects.
"""
import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "L2" / "scripts"))
import data_dictionary as dd  # noqa: E402

C = {k: dd.norm(k) for k in ("Activity ID", "Data element ID", "Data element label", "Description and definition",
                             "Data type", "List to include this data element in", "Quantity subtype", "Calculation",
                             "Validation condition", "Optionality", "Explain conditionality")}
CRMI_SHAREABLE = "http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-shareablestructuredefinition"
DRAFT_MARK = "drafted by author-logical-models"
TYPES = {"Boolean": "boolean", "String": "string", "Date": "date", "Time": "time", "DateTime": "dateTime",
         "ID": "Identifier", "Signature": "Signature", "Attachment": "Attachment",
         "List - select one": "Coding", "List - select all that apply": "Coding"}
QUANTITY = {"Integer quantity": "integer", "Decimal quantity": "decimal", "Duration": "Duration"}
CODED = {"Coding", "CodeableConcept", "code"}
ENTITY = re.compile(r"^(Logical|Profile|Extension|ValueSet|CodeSystem|Instance|Invariant|RuleSet|Mapping|Resource|Alias)\s*:\s*(\S+)")


# ------------------------------------------------------------------ helpers
def esc(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().replace("\\", "\\\\").replace('"', '\\"')


def camel(label):
    words = re.findall(r"[A-Za-z0-9]+", label or "")
    if not words:
        return "element"
    first = words[0].lower() if words[0].isupper() or len(words[0]) == 1 else words[0][0].lower() + words[0][1:]
    name = first + "".join(w[0].upper() + w[1:].lower() if w.isupper() and len(w) > 1 else w[0].upper() + w[1:] for w in words[1:])
    return name if name[0].isalpha() else "n" + name


def model_name(tab):
    return re.sub(r"[^A-Za-z0-9]", "", tab)


def domain_of(tabs):
    return next(iter(tabs)).split(".")[0] if tabs else "DAK"


def fhir_type(row):
    t = row.get(C["Data type"], "")
    if t == "Quantity":
        return QUANTITY.get(row.get(C["Quantity subtype"], ""), "Quantity")
    return TYPES.get(t)


def expected_card(row):
    lo = "1" if row.get(C["Optionality"]) == "R" else "0"
    hi = "*" if row.get(C["Data type"]) == "List - select all that apply" else "1"
    return lo, hi


def is_element(row):
    return row.get(C["Data type"]) != "List value"


def answers(rows):
    """List label (per sheet) -> [answer rows]."""
    out = {}
    for r in rows:
        if r.get(C["Data type"]) == "List value" or (r.get(C["List to include this data element in"]) and r.get(C["Data type"]) not in dd.LIST_TYPES):
            out.setdefault((r["_sheet"], r[C["List to include this data element in"]]), []).append(r)
    return out


def ig_config(ig):
    p = Path(ig, "sushi-config.yaml")
    if not p.exists():
        return {}
    try:
        return yaml.safe_load(p.read_text()) or {}
    except yaml.YAMLError:
        return {}


# ------------------------------------------------------------------ FSH reading
def parse_fsh(ig):
    """Entities in IG/input/fsh/**.fsh: {kind, name, id, file, title, description, carets, elements, bindings, codes, includes}."""
    ents = []
    for f in sorted(Path(ig, "input", "fsh").rglob("*.fsh")):
        cur, stack = None, []
        for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            line = re.sub(r"\s//.*$", "", raw.rstrip()) if not raw.lstrip().startswith("//") else ""
            m = ENTITY.match(line)
            if m:
                cur = {"kind": m.group(1), "name": m.group(2), "id": m.group(2), "file": f, "line": n, "title": None,
                       "description": None, "carets": [], "elements": {}, "order": [], "bindings": {}, "codes": [], "includes": []}
                ents.append(cur)
                stack = []
                continue
            if cur is None or not line.strip():
                continue
            km = re.match(r"^(Id|Title|Description|Parent)\s*:\s*(.*)$", line)
            if km and not line.startswith(" "):
                v = km.group(2).strip().strip('"')
                cur[{"Id": "id", "Title": "title", "Description": "description", "Parent": "parent"}[km.group(1)]] = v
                continue
            rm = re.match(r"^(\s*)\*\s+(.*)$", line)
            if not rm:
                continue
            indent, body = len(rm.group(1)), rm.group(2).strip()
            while stack and stack[-1][0] >= indent:
                stack.pop()
            prefix = stack[-1][1] if stack else None
            if body.startswith("^"):
                cm = re.match(r"^\^([\w\.\[\]\+=]+)\s*=\s*(.*)$", body)
                if cm:
                    cur["carets"].append((prefix, cm.group(1), cm.group(2).strip(), n))
                continue
            em = re.match(r'^([A-Za-z_][\w\.\[\]]*)\s+(\d+)\.\.(\d+|\*)\s+(.+?)(?:\s+"((?:[^"\\]|\\.)*)")?(?:\s+"((?:[^"\\]|\\.)*)")?\s*$', body)
            if cur["kind"] == "Logical" and em and not re.match(r"^(from|obeys|contains)\b", em.group(4)):
                path = f"{prefix}.{em.group(1)}" if prefix else em.group(1)
                types = [t.strip() for t in re.split(r"\s+or\s+", em.group(4))]
                if path in cur["elements"]:
                    cur["elements"][path]["dup"] = n
                else:
                    cur["elements"][path] = {"min": em.group(2), "max": em.group(3), "types": types, "short": em.group(5),
                                             "definition": em.group(6), "line": n, "codes": [], "comment": None}
                    cur["order"].append(path)
                stack.append((indent, path))
                continue
            bm = re.match(r"^([A-Za-z_][\w\.\[\]]*)\s+from\s+(\S+)(?:\s+\((\w+)\))?", body)
            if bm:
                path = f"{prefix}.{bm.group(1)}" if prefix else bm.group(1)
                cur["bindings"][path] = (bm.group(2), bm.group(3) or "", n)
                continue
            if cur["kind"] == "CodeSystem":
                cm = re.match(r'^#("?)([^"\s]+)\1(?:\s+"((?:[^"\\]|\\.)*)")?', body)
                if cm:
                    cur["codes"].append(cm.group(2))
                continue
            if cur["kind"] == "ValueSet":
                vm = re.match(r'^(?:include\s+)?(\S+?)#("?)([^"\s]+)\2', body)
                if vm:
                    cur["codes"].append((vm.group(1), vm.group(3)))
                elif "codes from" in body or "include" in body:
                    cur["includes"].append(body)
        # attach element-level carets
        for e in ents:
            if e["file"] != f or e["kind"] != "Logical":
                continue
            for path, key, val, n in e["carets"]:
                el = e["elements"].get(path) if path else None
                if el is None:
                    continue
                if key.startswith("code"):
                    m = re.match(r'(\S+?)#("?)([^"\s]+)\2', val)
                    if m:
                        el["codes"].append((m.group(1), m.group(3)))
                elif key == "comment":
                    el["comment"] = val.strip('"')
    return ents


def find(ents, kind, key):
    return [e for e in ents if e["kind"] == kind and key in (e["name"], e["id"])]


# ------------------------------------------------------------------ draft
def draft(workbook, ig, codesystem=None, binding="required"):
    issues = [i for i in dd.check(workbook) if i["severity"] == "error"]
    if issues:
        return {"refused": True, "reason": "the data dictionary has errors; fix them with author-data-dictionary first",
                "validationIssues": issues}
    tabs, rows = dd.read_rows(workbook)
    dom = domain_of(tabs)
    cs = codesystem or f"{dom}Concepts"
    cfg = ig_config(ig)
    pub = cfg.get("publisher")
    publisher = (pub.get("name") if isinstance(pub, dict) else pub) or "World Health Organization (WHO)"
    canonical = cfg.get("canonical", "")
    ents = parse_fsh(ig)
    fsh = Path(ig, "input", "fsh")
    ans = answers(rows)
    res = {"refused": False, "models": [], "valuesets": [], "codesystems": [], "skipped": [], "artifacts": [],
           "coverage": {"covered": [], "uncovered": []}, "validationIssues": []}

    def artifact(path, rtype, url_kind, name, sources, desc):
        a = {"path": str(Path(path).relative_to(ig)), "type": "fsh", "resourceType": rtype,
             "conformsTo": [CRMI_SHAREABLE] if rtype == "StructureDefinition" else [], "l2Sources": sources, "description": desc}
        if canonical:
            a["canonical"] = f"{canonical}/{url_kind}/{name}"
        res["artifacts"].append(a)

    # concepts CodeSystem: reuse, append missing codes, or draft
    all_codes = [(r[C["Data element ID"]], r[C["Data element label"]], r.get(C["Description and definition"], "")) for r in rows if r.get(C["Data element ID"])]
    existing_cs = find(ents, "CodeSystem", cs)
    if existing_cs:
        have = set(existing_cs[0]["codes"])
        missing = [c for c in all_codes if c[0] not in have]
        if missing:
            with open(existing_cs[0]["file"], "a", encoding="utf-8") as fh:
                fh.write(f"\n// {len(missing)} code(s) {DRAFT_MARK} from the data dictionary; refine with author-code-systems\n")
                for code, disp, d in missing:
                    fh.write(f'* #{code} "{esc(disp)}" "{esc(d) or esc(disp)}"\n')
            res["codesystems"].append(str(existing_cs[0]["file"].relative_to(ig)))
            artifact(existing_cs[0]["file"], "CodeSystem", "CodeSystem", existing_cs[0]["id"], [c[0] for c in missing],
                     f"Existing {cs}: added {len(missing)} data element code(s)")
    else:
        p = fsh / "codesystems" / f"{cs}.fsh"
        p.parent.mkdir(parents=True, exist_ok=True)
        lines = [f"// {DRAFT_MARK} from {Path(workbook).name}; refine with author-code-systems",
                 f"CodeSystem: {cs}", f'Title: "{esc(dom)} DAK concepts"',
                 f'Description: "Data element identifiers from the {esc(dom)} DAK core data dictionary."',
                 "* ^status = #draft", "* ^experimental = true", f'* ^publisher = "{esc(publisher)}"', "* ^caseSensitive = true"]
        lines += [f'* #{code} "{esc(disp)}" "{esc(d) or esc(disp)}"' for code, disp, d in all_codes]
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
        res["codesystems"].append(str(p.relative_to(ig)))
        artifact(p, "CodeSystem", "CodeSystem", cs, [c[0] for c in all_codes], f"Drafted {cs}: every data element ID")

    for tab, desc in tabs.items():
        elems = [r for r in rows if r["_sheet"] == tab and is_element(r)]
        if not elems:
            res["skipped"].append({"tab": tab, "reason": "no data elements"})
            continue
        name = model_name(tab)
        path = fsh / "models" / f"{name}.fsh"
        covered = [r[C["Data element ID"]] for r in rows if r["_sheet"] == tab]
        if path.exists() or find(ents, "Logical", name):
            res["skipped"].append({"tab": tab, "reason": f"model {name} already exists; not overwritten"})
            res["coverage"]["covered"] += covered
            continue
        lines = [f"// {DRAFT_MARK} from {Path(workbook).name}, tab \"{tab}\". Refine by hand, then run logical_models.py check.",
                 f"Logical: {name}", f'Title: "{esc(tab)}"',
                 f'Description: "{esc(desc) or "Data elements of the " + esc(tab) + " tab of the DAK core data dictionary."}"',
                 f'* ^meta.profile[+] = "{CRMI_SHAREABLE}"', f'* ^name = "{name}"', "* ^status = #draft", "* ^experimental = true",
                 f'* ^publisher = "{esc(publisher)}"']
        used = set()
        for r in elems:
            deid, label = r[C["Data element ID"]], r[C["Data element label"]]
            n = base = camel(label)
            k = 2
            while n in used:
                n, k = f"{base}{k}", k + 1
            used.add(n)
            t = fhir_type(r)
            if not t:
                res["validationIssues"].append({"severity": "warning", "location": f"{tab}!{r['_row']}", "rule": "data-type",
                                                "message": f"Data type '{r.get(C['Data type'])}' has no FHIR mapping; drafted as string"})
                t = "string"
            lo, hi = expected_card(r)
            lines.append(f'* {n} {lo}..{hi} {t} "{esc(label)}" "{esc(r.get(C["Description and definition"])) or esc(label)}"')
            lines.append(f"  * ^code[+] = {cs}#{deid}")
            notes = []
            if r.get(C["Optionality"]) == "C":
                notes.append("Conditional: " + r.get(C["Explain conditionality"], ""))
            if r.get(C["Calculation"]):
                notes.append("Calculation: " + r[C["Calculation"]])
            if r.get(C["Validation condition"]):
                notes.append("Validation: " + r[C["Validation condition"]])
            if notes:
                lines.append(f'  * ^comment = "{esc(" ".join(x.strip() if x.strip()[-1:] in ".!?" else x.strip() + "." for x in notes))}"')
            if r.get(C["Data type"]) in dd.LIST_TYPES:
                vs = deid
                opts = ans.get((tab, label), [])
                want = {o[C["Data element ID"]] for o in opts}
                # an existing ValueSet that already holds every answer code is reused, whatever its name
                holder = [e for e in ents if e["kind"] == "ValueSet" and want and want <= {c for _, c in e.get("codes", [])}]
                if holder and not find(ents, "ValueSet", vs):
                    vs = holder[0]["name"]
                    res["validationIssues"].append({"severity": "info", "location": f"{tab}!{r['_row']}", "rule": "binding",
                                                    "message": f"list '{label}' ({deid}) bound to existing ValueSet {vs}, which holds all its answers"})
                elif not (find(ents, "ValueSet", vs) or any(e.get("_drafted") == vs for e in ents)):
                    vp = fsh / "valuesets" / f"{vs}.fsh"
                    vp.parent.mkdir(parents=True, exist_ok=True)
                    vl = [f"// {DRAFT_MARK} from {Path(workbook).name}; refine with author-value-sets",
                          f"ValueSet: {vs}", f'Title: "{esc(label)} values"',
                          f'Description: "Answers for {esc(label)} ({deid}) in the DAK core data dictionary."',
                          f'* ^name = "{model_name(vs)}"', "* ^status = #draft", "* ^experimental = true", f'* ^publisher = "{esc(publisher)}"']
                    vl += [f'* {cs}#{o[C["Data element ID"]]} "{esc(o[C["Data element label"]])}"' for o in opts]
                    vp.write_text("\n".join(vl) + "\n", encoding="utf-8")
                    ents.append({"kind": "ValueSet", "name": vs, "id": vs, "_drafted": vs})
                    res["valuesets"].append(str(vp.relative_to(ig)))
                    artifact(vp, "ValueSet", "ValueSet", vs, [deid] + [o[C["Data element ID"]] for o in opts], f"Drafted answers for {label}")
                    if not opts:
                        res["validationIssues"].append({"severity": "warning", "location": f"{tab}!{r['_row']}", "rule": "valueset-codes",
                                                        "message": f"list '{label}' has no List value rows; ValueSet {vs} is empty"})
                lines.append(f"* {n} from {vs} ({binding})")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        res["models"].append(str(path.relative_to(ig)))
        res["coverage"]["covered"] += covered
        artifact(path, "StructureDefinition", "StructureDefinition", name, covered, f"Logical model for dictionary tab {tab}")
    return res


# ------------------------------------------------------------------ check
def check(ig, workbook):
    issues = []

    def add(sev, loc, rule, msg):
        issues.append({"severity": sev, "location": loc, "rule": rule, "message": msg})

    tabs, rows = dd.read_rows(workbook)
    ents = parse_fsh(ig)
    models = [e for e in ents if e["kind"] == "Logical"]
    if not models:
        add("error", str(Path(ig, "input", "fsh", "models")), "models", "no Logical models found under input/fsh")
    rel = lambda e, line=None: f"{e['file'].relative_to(ig)}:{line or e['line']}"

    by_file = {}
    for e in ents:
        by_file.setdefault(e["file"], []).append(e)
    for f, es in by_file.items():
        logs = [e for e in es if e["kind"] == "Logical"]
        if len(logs) > 1:
            add("error", str(f.relative_to(ig)), "file-layout", f"{len(logs)} logical models in one file; the SOP wants one per file")
        for e in logs:
            if f.stem not in (e["name"], e["id"]):
                add("warning", rel(e), "file-layout", f"file name '{f.name}' does not match model '{e['name']}'")

    code_at = {}
    for e in models:
        if not e["title"]:
            add("error", rel(e), "metadata", f"model {e['name']} has no Title")
        if not e["description"]:
            add("error", rel(e), "metadata", f"model {e['name']} has no Description")
        for path, key, _, n in e["carets"]:
            if key == "version":
                add("error", rel(e, n), "version", "^version is set; the publication process sets it (SOP: change tracking)")
        for path in e["order"]:
            el = e["elements"][path]
            loc = rel(e, el["line"])
            if not all(re.fullmatch(r"[a-z][A-Za-z0-9]*", seg) for seg in path.split(".")):
                add("error", loc, "element-name", f"element '{path}' is not camelCase")
            if "dup" in el:
                add("error", rel(e, el["dup"]), "element-name", f"element '{path}' is defined twice in {e['name']}")
            if not el["short"] or not el["definition"]:
                add("error", loc, "element-text", f"element '{path}' needs a short (label) and a definition")
            for cs, code in el["codes"]:
                code_at.setdefault(code, []).append((e, path))

    # concept codes exist in the CodeSystems defined in the IG
    css = {x for e in ents if e["kind"] == "CodeSystem" for x in (e["name"], e["id"])}
    cs_codes = {x: set(e["codes"]) for e in ents if e["kind"] == "CodeSystem" for x in (e["name"], e["id"])}
    for e in models:
        for path in e["order"]:
            for cs, code in e["elements"][path]["codes"]:
                if cs in css and code not in cs_codes[cs]:
                    add("error", rel(e, e["elements"][path]["line"]), "code-defined", f"code {cs}#{code} is not in CodeSystem {cs}")

    ans = answers(rows)
    for r in rows:
        if not is_element(r):
            continue
        deid, loc0 = r[C["Data element ID"]], f"{r['_sheet']}!{r['_row']}"
        hits = code_at.get(deid, [])
        if not hits:
            add("error", loc0, "coverage", f"data element {deid} '{r[C['Data element label']]}' is in no logical model (^code)")
            continue
        if len(hits) > 1:
            add("error", loc0, "coverage", f"data element {deid} is the ^code of {len(hits)} elements: " + ", ".join(f"{m['name']}.{p}" for m, p in hits))
        m, path = hits[0]
        el = m["elements"][path]
        loc = rel(m, el["line"])
        if not (m["title"] == r["_sheet"] or m["name"] == model_name(r["_sheet"])):
            add("warning", loc, "model-tab", f"{deid} is from tab '{r['_sheet']}' but sits in model {m['name']}; fine if the model was split or shared on purpose")
        lo, hi = expected_card(r)
        if (lo == "1") != (el["min"] != "0"):
            add("error", loc, "cardinality", f"{path} is {el['min']}..{el['max']} but optionality is {r.get(C['Optionality']) or '-'} (R → min 1, O/C → min 0)")
        if hi == "*" and el["max"] == "1":
            add("error", loc, "cardinality", f"{path} is a 'select all that apply' list, so max must be *")
        if r.get(C["Optionality"]) == "C" and not el["comment"]:
            add("error", loc, "conditionality", f"{path} is conditional; put the condition ('{r.get(C['Explain conditionality'])}') in ^comment or an invariant")
        want = fhir_type(r)
        if r.get(C["Data type"]) in dd.LIST_TYPES:
            if not set(el["types"]) & CODED:
                add("error", loc, "data-type", f"{path} is a list but typed {el['types']}; use Coding or CodeableConcept")
            b = m["bindings"].get(path)
            if not b:
                add("error", loc, "binding", f"{path} is a coded list with no ValueSet binding")
                continue
            vs = find(ents, "ValueSet", b[0])
            if not vs:
                add("error", rel(m, b[2]), "binding", f"{path} is bound to '{b[0]}', which is not a ValueSet defined under input/fsh")
                continue
            if vs[0]["includes"] and not vs[0]["codes"]:
                add("info", rel(vs[0]), "valueset-codes", f"ValueSet {b[0]} uses include rules; its answer codes were not checked")
                continue
            have = {c for _, c in vs[0]["codes"]}
            miss = [o[C["Data element ID"]] for o in ans.get((r["_sheet"], r[C["Data element label"]]), []) if o[C["Data element ID"]] not in have]
            if miss:
                add("error", rel(vs[0]), "valueset-codes", f"ValueSet {b[0]} lacks answer code(s) {miss} of list {deid}")
        elif want and want not in el["types"]:
            add("warning", loc, "data-type", f"{path} is typed {el['types']}; the dictionary type maps to {want}")
    return issues


# ------------------------------------------------------------------ selftest
GOOD = {"TB.A.Registration": [
    {"Activity ID": "TB.A1", "Activity name": "Register client", "Data element ID": "TB.A1.DE.1", "Data element label": "Date of birth",
     "Description and definition": "The client's date of birth", "Data type": "Date", "Optionality": "R", "Validation condition": "Not in the future"},
    {"Activity ID": "TB.A1", "Activity name": "Register client", "Data element ID": "TB.A1.DE.2", "Data element label": "Age (years)",
     "Description and definition": "Age in completed years", "Data type": "Quantity", "Quantity subtype": "Integer quantity",
     "Optionality": "R", "Calculation": "Completed years since Date of birth"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.1", "Data element label": "HIV status",
     "Description and definition": "The client's HIV status", "Data type": "List - select one", "Optionality": "R"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.2", "Data element label": "HIV positive",
     "Description and definition": "Client is HIV positive", "Data type": "List value", "List to include this data element in": "HIV status"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.3", "Data element label": "HIV negative",
     "Description and definition": "Client is HIV negative", "Data type": "List value", "List to include this data element in": "HIV status"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.4", "Data element label": "Date of HIV test",
     "Description and definition": "Date of the most recent HIV test", "Data type": "Date", "Optionality": "C",
     "Explain conditionality": "Required if HIV status is HIV positive or HIV negative"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.5", "Data element label": "TB symptoms",
     "Description and definition": "W4SS symptoms present", "Data type": "List - select all that apply", "Optionality": "R"},
    {"Activity ID": "TB.A2", "Activity name": "Record HIV status", "Data element ID": "TB.A2.DE.6", "Data element label": "Cough",
     "Description and definition": "Current cough", "Data type": "List value", "List to include this data element in": "TB symptoms"}]}

SUSHI_CONFIG = """id: smart.skills.logicalmodels.selftest
canonical: http://example.org/fhir/smart-skills-selftest
name: LogicalModelsSelftest
title: logical_models.py selftest
status: draft
version: 0.1.0
fhirVersion: 4.0.1
FSHOnly: true
publisher:
  name: World Health Organization (WHO)
"""


def _project(d):
    ig = Path(d)
    (ig / "input" / "fsh").mkdir(parents=True, exist_ok=True)
    (ig / "sushi-config.yaml").write_text(SUSHI_CONFIG)
    wb = dd.init("TB", [("A", "Registration")], ig / "input" / "dictionary" / "TB DAK_core data dictionary.xlsx")
    dd._fill(wb, GOOD)
    return ig, wb


def selftest(emit=None):
    failures = []
    model = "input/fsh/models/TBARegistration.fsh"
    breaks = {
        "coverage": lambda s: re.sub(r"\* dateOfBirth .*\n(  \*.*\n)*", "", s),
        "cardinality": lambda s: s.replace("* hivStatus 1..1", "* hivStatus 0..1"),
        "binding": lambda s: re.sub(r"\* hivStatus from .*\n", "", s),
        "element-name": lambda s: s.replace("* ageYears ", "* dateOfBirth "),
        "version": lambda s: s.replace("* ^status = #draft", "* ^status = #draft\n* ^version = \"1.0.0\""),
    }
    with tempfile.TemporaryDirectory() as d:
        ig, wb = _project(Path(d, "ig"))
        res = draft(wb, ig)
        if res["refused"]:
            failures.append(f"draft refused a valid dictionary: {res['validationIssues']}")
        else:
            errs = [i for i in check(ig, wb) if i["severity"] == "error"]
            if errs:
                failures.append(f"drafted models reported errors: {errs}")
            again = draft(wb, ig)
            if again["models"] or not any("already exists" in s["reason"] for s in again["skipped"]):
                failures.append("a second draft overwrote an existing model")
            good = Path(ig, model).read_text()
            for rule, brk in breaks.items():
                Path(ig, model).write_text(brk(good))
                if not any(i["rule"] == rule and i["severity"] == "error" for i in check(ig, wb)):
                    failures.append(f"break '{rule}' was not reported")
            Path(ig, model).write_text(good)
        reuse, rwb = _project(Path(d, "reuse"))
        Path(reuse, "input/fsh/valuesets").mkdir(parents=True)
        Path(reuse, "input/fsh/valuesets/HIVStatus.fsh").write_text(
            'ValueSet: HIVStatus\nId: hiv-status\nTitle: "HIV status"\nDescription: "Shared HIV status answers"\n'
            '* include TBConcepts#TB.A2.DE.2 "HIV positive"\n* include TBConcepts#TB.A2.DE.3 "HIV negative"\n')
        draft(rwb, reuse)
        if Path(reuse, "input/fsh/valuesets/TB.A2.DE.1.fsh").exists() or "* hivStatus from HIVStatus" not in Path(reuse, model).read_text():
            failures.append("an existing ValueSet holding the list's answers under another name was not reused")
        bad, bwb = _project(Path(d, "bad"))
        dd._fill(bwb, {"TB.A.Registration": [{**GOOD["TB.A.Registration"][0]}]})  # duplicate ID
        if not draft(bwb, bad)["refused"]:
            failures.append("draft accepted a dictionary with errors")
    if emit:
        ig, wb = _project(Path(emit))
        draft(wb, ig)
        print(f"emitted SUSHI project: {ig}")
    for f in failures:
        print("FAIL", f)
    print("selftest:", "FAILED" if failures else f"passed (draft + check clean, no overwrite, {len(breaks)} breaks detected, broken dictionary refused)")
    return 1 if failures else 0


# ------------------------------------------------------------------ cli
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("draft", help="draft logical models, ValueSets and the concepts CodeSystem from a dictionary")
    a.add_argument("workbook")
    a.add_argument("--ig", default=".", help="IG repository root (holds sushi-config.yaml and input/fsh)")
    a.add_argument("--codesystem", help="concepts CodeSystem name (default <DOMAIN>Concepts)")
    a.add_argument("--binding", default="required", choices=["required", "extensible", "preferred", "example"])
    c = sub.add_parser("check", help="check the IG's logical models against the dictionary")
    c.add_argument("--ig", default=".")
    c.add_argument("--dictionary", required=True)
    c.add_argument("--json", action="store_true")
    s = sub.add_parser("selftest")
    s.add_argument("--emit", help="also write a SUSHI project with drafted models to this directory")
    args = ap.parse_args()
    if args.cmd == "draft":
        res = draft(args.workbook, args.ig, args.codesystem, args.binding)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        sys.exit(1 if res["refused"] else 0)
    elif args.cmd == "check":
        issues = check(args.ig, args.dictionary)
        if args.json:
            print(json.dumps(issues, indent=2, ensure_ascii=False))
        else:
            for i in issues:
                print(f"{i['severity'].upper():8} {i['location']}  [{i['rule']}] {i['message']}")
            e = sum(i["severity"] == "error" for i in issues)
            print(f"{e} error(s), {len(issues) - e} other finding(s)")
        sys.exit(1 if any(i["severity"] == "error" for i in issues) else 0)
    else:
        sys.exit(selftest(args.emit))


if __name__ == "__main__":
    main()
