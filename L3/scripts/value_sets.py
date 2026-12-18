#!/usr/bin/env python3
"""Draft and check FHIR ValueSets (FSH) for the coded elements of a WHO DAK, from its core data dictionary (v2.1).

Used by the smart-skills `author-value-sets` skill. Follows the starter-kit SOP `l3_valuesets.md`,
with one deliberate choice: value sets hold the DAK concept codes (`<DOMAIN>Concepts#<data element ID>`)
that the logical models use; codes from ICD-11, LOINC, SNOMED and the like belong in ConceptMaps.

  value_sets.py draft WORKBOOK --ig DIR [--codesystem NAME]
  value_sets.py check --ig DIR --dictionary WORKBOOK [--tx URL] [--allow-snomed] [--json]
  value_sets.py selftest [--emit DIR]

`draft` finds each list's ValueSet (the logical model's binding, else one named after the list's
data element ID, else one holding all its answers). It rewrites ValueSets that
author-logical-models drafted, writes missing ones, and never edits any other ValueSet: gaps in
those are reported for the terminology team. `check` prints validationIssue objects.
"""
import argparse
import json
import re
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import logical_models as lm  # noqa: E402
from logical_models import C, dd  # noqa: E402

CRMI = "http://hl7.org/fhir/uv/crmi/StructureDefinition/"
PROFILES = [CRMI + "crmi-shareablevalueset", CRMI + "crmi-computablevalueset",
            "http://smart.who.int/base/StructureDefinition/SGValueSet"]
FHIR_NAME = re.compile(r"^[A-Z][A-Za-z0-9_]{0,254}$")
SNOMED = "http://snomed.info/sct"


# ------------------------------------------------------------------ helpers
def aliases(ig):
    out = {}
    for f in Path(ig, "input", "fsh").rglob("*.fsh"):
        for m in re.finditer(r"^Alias:\s*(\S+)\s*=\s*(\S+)", f.read_text(encoding="utf-8"), re.M):
            out[m.group(1)] = m.group(2)
    return out


def vs_name(deid, label):
    words = re.findall(r"[A-Za-z0-9]+", label or "")
    n = lm.model_name(deid) + "".join(w if w.isupper() else w[0].upper() + w[1:] for w in words)
    return n if FHIR_NAME.match(n) else "VS" + re.sub(r"[^A-Za-z0-9_]", "", n)


def drafted_by_lm(e):
    """True when the comment line right above the ValueSet is author-logical-models' draft marker."""
    lines = e["file"].read_text(encoding="utf-8").splitlines()
    i = e["line"] - 2
    while i >= 0 and lines[i].strip() == "":
        i -= 1
    return i >= 0 and lines[i].lstrip().startswith("//") and lm.DRAFT_MARK in lines[i]


def block(e, ents):
    """(start, end) 0-based line span of entity e in its file, including its leading comment lines."""
    lines = e["file"].read_text(encoding="utf-8").splitlines()
    start = e["line"] - 1
    while start > 0 and (lines[start - 1].lstrip().startswith("//") or not lines[start - 1].strip()):
        start -= 1
    nxt = [x["line"] - 1 for x in ents if x.get("file") == e["file"] and x["line"] > e["line"]]
    end = min(nxt) if nxt else len(lines)
    while end > e["line"] and (lines[end - 1].lstrip().startswith("//") or not lines[end - 1].strip()) and nxt:
        end -= 1
    return start, end


def lists_of(rows):
    return [r for r in rows if r.get(C["Data type"]) in dd.LIST_TYPES]


def locate(r, ents, ans):
    """ValueSet entity (or external canonical string) for a list row, and how it was found."""
    deid = r[C["Data element ID"]]
    for e in ents:
        if e["kind"] != "Logical":
            continue
        for p in e["order"]:
            if any(c == deid for _, c in e["elements"][p]["codes"]) and p in e["bindings"]:
                target = e["bindings"][p][0]
                hit = lm.find(ents, "ValueSet", target)
                if hit or "/" in target:
                    return (hit[0] if hit else target), f"bound by {e['name']}.{p}"
    hit = lm.find(ents, "ValueSet", deid)
    if hit:
        return hit[0], "named after the data element ID"
    want = {o[C["Data element ID"]] for o in ans.get((r["_sheet"], r[C["Data element label"]]), [])}
    for e in ents:
        if e["kind"] == "ValueSet" and want and want <= {c for _, c in e["codes"]}:
            return e, "holds all the list's answers"
    return None, None


def caret(e, key):
    return [v for p, k, v, _ in e["carets"] if p is None and k.split("[")[0] == key]


def render(r, opts, cs, publisher, extra=()):
    label, deid = r[C["Data element label"]], r[C["Data element ID"]]
    desc = r.get(C["Description and definition"]) or f"Answers for {label}"
    lines = [f"// Value set for the DAK list {deid} '{lm.esc(label)}'. Authored with author-value-sets; DAK codes only (external codes go in ConceptMaps).",
             f"ValueSet: {deid}", f'Title: "{lm.esc(label)}"',
             f'Description: "Allowed answers for {lm.esc(label)} ({deid}): {lm.esc(desc)}"']
    lines += [f'* ^meta.profile[+] = "{p}"' for p in PROFILES]
    lines += [f'* ^name = "{vs_name(deid, label)}"', "* ^status = #draft", "* ^experimental = false",
              "* ^immutable = false", f'* ^publisher = "{lm.esc(publisher)}"']
    lines += [f'* {cs}#{o[C["Data element ID"]]} "{lm.esc(o[C["Data element label"]])}"' for o in opts]
    lines += list(extra)
    return lines


# ------------------------------------------------------------------ draft
def draft(workbook, ig, codesystem=None):
    errs = [i for i in dd.check(workbook) if i["severity"] == "error"]
    if errs:
        return {"refused": True, "reason": "the data dictionary has errors; fix them with author-data-dictionary first", "validationIssues": errs}
    tabs, rows = dd.read_rows(workbook)
    cs = codesystem or f"{lm.domain_of(tabs)}Concepts"
    ents = lm.parse_fsh(ig)
    cse = lm.find(ents, "CodeSystem", cs)
    if not cse:
        return {"refused": True, "reason": f"CodeSystem {cs} is not in input/fsh; author it first (author-code-systems, or author-logical-models drafts it)",
                "validationIssues": [{"severity": "error", "location": "input/fsh/codesystems", "rule": "codesystem",
                                      "message": f"required input l3.codesystems missing: no CodeSystem {cs} under input/fsh"}]}
    cs_codes = set(cse[0]["codes"])
    cfg = lm.ig_config(ig)
    pub = cfg.get("publisher")
    publisher = (pub.get("name") if isinstance(pub, dict) else pub) or "World Health Organization (WHO)"
    canonical = cfg.get("canonical", "")
    ans = lm.answers(rows)
    res = {"refused": False, "written": [], "refined": [], "untouched": [], "artifacts": [],
           "coverage": {"covered": [], "uncovered": []}, "validationIssues": []}

    def issue(sev, loc, rule, msg):
        res["validationIssues"].append({"severity": sev, "location": loc, "rule": rule, "message": msg})

    def artifact(path, name, r, opts, desc):
        a = {"path": str(Path(path).relative_to(ig)), "type": "fsh", "resourceType": "ValueSet", "conformsTo": PROFILES[:2],
             "l2Sources": [r[C["Data element ID"]]] + [o[C["Data element ID"]] for o in opts], "description": desc}
        if canonical:
            a["canonical"] = f"{canonical}/ValueSet/{name}"
        res["artifacts"].append(a)

    for r in lists_of(rows):
        deid, label = r[C["Data element ID"]], r[C["Data element label"]]
        loc = f"{r['_sheet']}!{r['_row']}"
        opts = ans.get((r["_sheet"], label), [])
        want = [o[C["Data element ID"]] for o in opts]
        for code in want + [deid]:
            if code not in cs_codes:
                issue("error", loc, "code-defined", f"{cs} has no code {code}; add it with author-code-systems")
        if not opts:
            issue("warning", loc, "codes", f"list {deid} '{label}' has no List value rows; its ValueSet is empty")
        vs, how = locate(r, ents, ans)
        if isinstance(vs, str):
            res["untouched"].append(vs)
            res["coverage"]["covered"].append(deid)
            issue("info", loc, "reuse", f"{deid} is bound to external ValueSet {vs}; check it covers {want}")
            continue
        if vs is None:
            p = Path(ig, "input", "fsh", "valuesets", f"{deid}.fsh")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("\n".join(render(r, opts, cs, publisher)) + "\n", encoding="utf-8")
            res["written"].append(str(p.relative_to(ig)))
            artifact(p, deid, r, opts, f"New value set for {label}")
        elif drafted_by_lm(vs):
            have = vs["codes"]
            extra = [f"* {s}#{c}" for s, c in have if c not in want]
            if extra:
                issue("warning", str(vs["file"].relative_to(ig)), "codes", f"kept codes outside the L2 list: {[c for _, c in have if c not in want]}")
            lines = vs["file"].read_text(encoding="utf-8").splitlines()
            a, b = block(vs, ents)
            new = render(r, opts, cs, publisher, extra)
            new[1] = f"ValueSet: {vs['name']}"
            if vs["id"] != vs["name"]:
                new.insert(2, f"Id: {vs['id']}")
            vs["file"].write_text("\n".join(lines[:a] + new + lines[b:]) + "\n", encoding="utf-8")
            res["refined"].append(str(vs["file"].relative_to(ig)))
            artifact(vs["file"], vs["id"], r, opts, f"Refined the value set drafted by author-logical-models for {label} ({how})")
        else:
            have = {c for _, c in vs["codes"]}
            res["untouched"].append(str(vs["file"].relative_to(ig)))
            miss = [c for c in want if c not in have]
            extra = sorted(have - set(want))
            if extra:
                issue("warning", str(vs["file"].relative_to(ig)), "codes", f"existing ValueSet {vs['name']} has codes outside the L2 list {deid}: {extra}")
            if miss:
                issue("error", str(vs["file"].relative_to(ig)), "codes",
                      f"existing ValueSet {vs['name']} ({how}) lacks L2 value(s) {miss} of {deid}; it was not edited: ask its owners (terminology team) and the L2 author")
                res["coverage"]["uncovered"].append({"id": deid, "reason": f"ValueSet {vs['name']} lacks {miss}; not edited (owned elsewhere)"})
                continue
        res["coverage"]["covered"].append(deid)
    return res


# ------------------------------------------------------------------ check
def tx_validate(tx, system, code, cache={}):  # noqa: B006
    key = (system, code)
    if key not in cache:
        q = urllib.parse.urlencode({"url": system, "code": code})
        req = urllib.request.Request(f"{tx.rstrip('/')}/CodeSystem/$validate-code?{q}", headers={"Accept": "application/fhir+json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                params = {p["name"]: p for p in json.load(resp).get("parameter", [])}
            ok = params.get("result", {}).get("valueBoolean", False)
            inactive = params.get("inactive", {}).get("valueBoolean", False)
            msg = params.get("message", {}).get("valueString", "")
            cache[key] = (ok, inactive, msg)
        except Exception as e:  # noqa: BLE001
            cache[key] = (None, False, f"terminology server error: {e}")
    return cache[key]


def check(ig, workbook, tx=None, allow_snomed=False):
    issues = []

    def add(sev, loc, rule, msg):
        issues.append({"severity": sev, "location": loc, "rule": rule, "message": msg})

    tabs, rows = dd.read_rows(workbook)
    ents = lm.parse_fsh(ig)
    al = aliases(ig)
    ans = lm.answers(rows)
    local = {x: set(e["codes"]) for e in ents if e["kind"] == "CodeSystem" for x in (e["name"], e["id"])}
    rel = lambda e, n=None: f"{e['file'].relative_to(ig)}:{n or e['line']}"
    in_scope = {}
    for r in lists_of(rows):
        deid, label = r[C["Data element ID"]], r[C["Data element label"]]
        loc = f"{r['_sheet']}!{r['_row']}"
        vs, how = locate(r, ents, ans)
        if vs is None:
            add("error", loc, "coverage", f"list {deid} '{label}' has no ValueSet (none bound, none named {deid}, none holding its answers)")
            continue
        if isinstance(vs, str):
            add("info", loc, "coverage", f"list {deid} is bound to external ValueSet {vs}; not checked here")
            continue
        in_scope[(vs["file"], vs["line"])] = vs
        have = {c for _, c in vs["codes"]}
        want = [o[C["Data element ID"]] for o in ans.get((r["_sheet"], label), [])]
        miss = [c for c in want if c not in have]
        if vs["includes"] and not vs["codes"]:
            add("info", rel(vs), "codes", f"ValueSet {vs['name']} uses include rules only; answers of {deid} not checked")
        elif miss:
            add("error", rel(vs), "codes", f"ValueSet {vs['name']} ({how}) lacks answer code(s) {miss} of list {deid}")
        extra = sorted(have - set(want))
        if extra:
            add("warning", rel(vs), "codes", f"ValueSet {vs['name']} has codes outside list {deid}: {extra}")
    for e in ents:
        if e["kind"] != "Logical":
            continue
        for p, (target, _, n) in e["bindings"].items():
            if "/" in target:
                continue
            if not lm.find(ents, "ValueSet", target):
                add("error", rel(e, n), "binding", f"{e['name']}.{p} is bound to '{target}', which is not a ValueSet in input/fsh")
    for vs in in_scope.values():
        loc = rel(vs)
        if drafted_by_lm(vs):
            add("error", loc, "unrefined", f"ValueSet {vs['name']} is still author-logical-models' draft; refine it")
        if caret(vs, "version"):
            add("error", loc, "version", f"ValueSet {vs['name']} sets ^version; the publication process sets it")
        missing = [k for k, v in (("Title", vs["title"]), ("Description", vs["description"]),
                                  ("^publisher", caret(vs, "publisher")), ("^status", caret(vs, "status"))) if not v]
        names = [v.strip('"') for v in caret(vs, "name")] or [vs["name"]]
        if not FHIR_NAME.match(names[-1]):
            missing.append(f"a valid ^name (got '{names[-1]}')")
        profs = " ".join(caret(vs, "meta.profile"))
        missing += [f"meta.profile {p.rsplit('/', 1)[1]}" for p in PROFILES[:2] if p not in profs]
        if missing:
            add("error", loc, "metadata", f"ValueSet {vs['name']} lacks {', '.join(missing)}")
        for sys_, code in vs["codes"]:
            url = al.get(sys_, sys_)
            if sys_ in local:
                if code not in local[sys_]:
                    add("error", loc, "code-defined", f"{sys_}#{code} is not in CodeSystem {sys_}")
                continue
            if url == SNOMED and not allow_snomed:
                add("warning", loc, "snomed", f"{code} is SNOMED CT; use it only where SNOMED CT is licensed and supported")
            if not tx:
                add("info", loc, "tx", f"{url}#{code} not validated (no --tx terminology server)")
                continue
            ok, inactive, msg = tx_validate(tx, url, code)
            if ok is None:
                add("warning", loc, "tx", f"{url}#{code}: {msg}")
            elif not ok:
                add("error", loc, "tx", f"{url}#{code} is not a valid code: {msg}")
            elif inactive:
                add("error", loc, "tx", f"{url}#{code} is inactive (deprecated)")
    return issues


# ------------------------------------------------------------------ selftest
def _ig(d, approved=None):
    ig, wb = lm._project(Path(d))
    if approved:
        p = Path(ig, "input/fsh/valuesets/TB.A2.DE.1.fsh")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(approved)
    lm.draft(wb, ig)
    return ig, wb


APPROVED = ("ValueSet: TB.A2.DE.1\nTitle: \"HIV status\"\nDescription: \"Approved HIV status answers\"\n"
            + "".join(f'* ^meta.profile[+] = "{p}"\n' for p in PROFILES)
            + '* ^name = "HIVStatus"\n* ^status = #active\n* ^experimental = false\n* ^publisher = "WHO"\n'
            + '* TBConcepts#TB.A2.DE.2 "HIV positive"\n')


def selftest(emit=None):
    failures = []
    vsdir = "input/fsh/valuesets"
    breaks = {
        "coverage": lambda ig: Path(ig, vsdir, "TB.A2.DE.5.fsh").unlink(),
        "codes": lambda ig: _edit(ig, "TB.A2.DE.1.fsh", lambda s: s.replace('* TBConcepts#TB.A2.DE.3 "HIV negative"\n', "")),
        "version": lambda ig: _edit(ig, "TB.A2.DE.1.fsh", lambda s: s.replace("* ^status = #draft", '* ^status = #draft\n* ^version = "1.0"')),
        "metadata": lambda ig: _edit(ig, "TB.A2.DE.1.fsh", lambda s: s.replace(f'* ^meta.profile[+] = "{PROFILES[1]}"\n', "")),
        "unrefined": lambda ig: _edit(ig, "TB.A2.DE.1.fsh", lambda s: f"// {lm.DRAFT_MARK} from x.xlsx; refine with author-value-sets\n" + s.split("\n", 1)[1]),
    }
    with tempfile.TemporaryDirectory() as d:
        ig, wb = _ig(Path(d, "ig"))
        res = draft(wb, ig)
        if res["refused"]:
            failures.append(f"draft refused: {res}")
        errs = [i for i in check(ig, wb) if i["severity"] == "error"]
        if errs:
            failures.append(f"refined value sets reported errors: {errs}")
        if len(res["refined"]) != 2:
            failures.append(f"expected 2 refined drafts, got {res['refined']}")
        for rule, brk in breaks.items():
            t = Path(d, f"b-{rule}")
            ig2, wb2 = _ig(t)
            draft(wb2, ig2)
            brk(ig2)
            if not any(i["rule"] == rule and i["severity"] == "error" for i in check(ig2, wb2)):
                failures.append(f"break '{rule}' was not reported")
        ig3, wb3 = _ig(Path(d, "approved"), APPROVED)
        before = Path(ig3, vsdir, "TB.A2.DE.1.fsh").read_text()
        r3 = draft(wb3, ig3)
        if Path(ig3, vsdir, "TB.A2.DE.1.fsh").read_text() != before:
            failures.append("an approved ValueSet was edited")
        if not any(i["rule"] == "codes" and "TB.A2.DE.3" in i["message"] for i in r3["validationIssues"]):
            failures.append("the approved ValueSet's missing answer was not reported")
        if "TB.A2.DE.1" in r3["coverage"]["covered"] or not any(u["id"] == "TB.A2.DE.1" for u in r3["coverage"]["uncovered"]):
            failures.append("a list whose approved ValueSet has a gap was counted as covered")
        ig4 = Path(d, "nocs")
        lm._project(ig4)
        if not draft(Path(ig4, "input/dictionary/TB DAK_core data dictionary.xlsx"), ig4)["refused"]:
            failures.append("draft ran without the concepts CodeSystem")
    if emit:
        ig, wb = _ig(Path(emit))
        draft(wb, ig)
        print(f"emitted SUSHI project: {ig}")
    for f in failures:
        print("FAIL", f)
    print("selftest:", "FAILED" if failures else f"passed (refine + check clean, {len(breaks)} breaks detected, approved value set untouched, missing CodeSystem refused)")
    return 1 if failures else 0


def _edit(ig, name, fn):
    p = Path(ig, "input/fsh/valuesets", name)
    p.write_text(fn(p.read_text()))


# ------------------------------------------------------------------ cli
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("draft", help="refine drafted ValueSets and write missing ones from the dictionary")
    a.add_argument("workbook")
    a.add_argument("--ig", default=".")
    a.add_argument("--codesystem", help="concepts CodeSystem name (default <DOMAIN>Concepts)")
    c = sub.add_parser("check", help="check the IG's ValueSets against the dictionary")
    c.add_argument("--ig", default=".")
    c.add_argument("--dictionary", required=True)
    c.add_argument("--tx", help="FHIR terminology server base, e.g. https://tx.fhir.org/r4")
    c.add_argument("--allow-snomed", action="store_true")
    c.add_argument("--json", action="store_true")
    s = sub.add_parser("selftest")
    s.add_argument("--emit")
    args = ap.parse_args()
    if args.cmd == "draft":
        res = draft(args.workbook, args.ig, args.codesystem)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        sys.exit(1 if res["refused"] else 0)
    elif args.cmd == "check":
        issues = check(args.ig, args.dictionary, args.tx, args.allow_snomed)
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
