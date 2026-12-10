#!/usr/bin/env python3
"""Check the smart-skills repository: skill files, contracts, manifests, process map and upstream links.

Usage:
    python scripts/validate_repo.py                     # checks upstream on WHO smart-base main over HTTPS
    python scripts/validate_repo.py --offline           # skip the upstream checks
    python scripts/validate_repo.py --smart-base PATH   # read upstream files from a local smart-base checkout
    python scripts/validate_repo.py --strict            # treat warnings as errors

Upstream files (BPMN processes and the l2-dak-authoring contract) live in
WorldHealthOrganization/smart-base. Until they are on its main branch
(WorldHealthOrganization/smart-base#340), a missing file is a warning, not an error.
"""
import argparse, json, re, sys, urllib.error, urllib.request
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("python package 'pyyaml' is required: pip install pyyaml jsonschema")

ROOT = Path(__file__).resolve().parent.parent
LAYERS = ("L2", "L3", "QA")
UPSTREAM_RAW = "https://raw.githubusercontent.com/WorldHealthOrganization/smart-base/main/"
UPSTREAM_CONTRACT = "smart-base/L2/schemas/skills/l2-dak-authoring/input.schema.json"
UPSTREAM_OUTPUT = "smart-base/L2/schemas/skills/l2-dak-authoring/output.schema.json"

# Starter-kit SOP sections every scaffold must cover (file, section prefix).
REQUIRED_SOP = [("l2_dak_authoring.md", s) for s in (
    "2.1.1", "2.1.2", "2.1.3", "2.1.4", "2.1.5.1", "2.1.5.2", "2.1.5.3", "2.1.5.4", "2.1.5.5", "2.1.5.6", "2.1.6", "2.2",
    "DAK components, 9")] + [(f, "") for f in (
    "l3_logicalmodels.md", "l3_profiles.md", "l3_forms.md", "l3_structuremaps.md", "l3_codesystems.md", "l3_valuesets.md",
    "l3_conceptmaps.md", "l3_cql.md", "l3_libraries.md", "l3_decisiontables.md", "l3_processes.md", "l3_personas.md",
    "l3_indicators.md", "l3_requirements.md", "l3_scenarios.md", "l3_testing.md", "l3_examples.md")]

errors, warnings = [], []
def err(msg): errors.append(msg)
def warn(msg): warnings.append(msg)

def load_json(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception as e:  # noqa: BLE001
        err(f"{p}: not valid JSON ({e})")
        return None

def frontmatter(p):
    m = re.match(r"^---\n(.*?)\n---\n", p.read_text(), re.S)
    if not m:
        return None
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        err(f"{p.relative_to(ROOT)}: frontmatter is not valid YAML ({e})")
        return None
    return fm if isinstance(fm, dict) else None

def load_yaml(p):
    try:
        return yaml.safe_load(Path(p).read_text())
    except Exception as e:  # noqa: BLE001
        err(f"{p}: not valid YAML ({e})")
        return None

class Upstream:
    def __init__(self, offline, local):
        self.offline, self.local, self.cache = offline, Path(local) if local else None, {}
    def get(self, path):
        """Return file text, or None when it is not on upstream main (yet)."""
        if self.offline:
            return None
        if path in self.cache:
            return self.cache[path]
        text = None
        if self.local:
            f = self.local / path
            text = f.read_text() if f.exists() else None
        else:
            try:
                with urllib.request.urlopen(UPSTREAM_RAW + path, timeout=30) as r:
                    text = r.read().decode()
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    warn(f"upstream {path}: HTTP {e.code}")
            except Exception as e:  # noqa: BLE001
                warn(f"upstream {path}: {e}")
        self.cache[path] = text
        return text

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--smart-base", dest="smart_base")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    up = Upstream(a.offline, a.smart_base)

    try:
        import jsonschema
        Draft7 = jsonschema.Draft7Validator
    except ImportError:
        jsonschema, Draft7 = None, None
        warn("python package 'jsonschema' is not installed: schema metaschema and instance checks skipped (pip install jsonschema)")

    # ---- common definitions
    common = {}
    for f in sorted((ROOT / "schemas/common").glob("*.schema.json")):
        d = load_json(f)
        if d is None:
            continue
        name = d.get("x-definition")
        if not name:
            err(f"{f.relative_to(ROOT)}: x-definition must name the definition it holds")
            continue
        body = {k: v for k, v in d.items() if k not in ("$schema", "$id", "x-definition", "x-origin", "definitions")}
        common[name] = body
        if Draft7:
            try: Draft7.check_schema(d)
            except jsonschema.SchemaError as e: err(f"{f.relative_to(ROOT)}: invalid draft-07 schema: {e.message}")

    # ---- skills
    skills = {}
    META_KEYS = ("layer", "package", "status", "namedBy", "consumes", "consumesOptional", "produces", "sopRefs", "sgauthoringCode")
    for layer in LAYERS:
        for pkg_dir in sorted((ROOT / layer / "skills").glob("*/")):
            manifest = load_json(pkg_dir / "package-manifest.json") if (pkg_dir / "package-manifest.json").exists() else None
            if manifest is None:
                err(f"{pkg_dir.relative_to(ROOT)}: missing package-manifest.json")
                continue
            on_disk = sorted(p.stem for p in pkg_dir.glob("*.md"))
            if sorted(manifest.get("skills", [])) != on_disk:
                err(f"{pkg_dir.relative_to(ROOT)}/package-manifest.json: skills {sorted(manifest.get('skills', []))} != files {on_disk}")
            if manifest.get("name") != pkg_dir.name:
                err(f"{pkg_dir.relative_to(ROOT)}/package-manifest.json: name '{manifest.get('name')}' != folder '{pkg_dir.name}'")
            for md in sorted(pkg_dir.glob("*.md")):
                sid, rel = md.stem, md.relative_to(ROOT)
                if sid in skills:
                    err(f"{rel}: duplicate skill id '{sid}'")
                fm = frontmatter(md)
                if fm is None:
                    if not md.read_text().startswith("---\n"):
                        err(f"{rel}: no YAML frontmatter")
                    continue
                if fm.get("name") != sid:
                    err(f"{rel}: frontmatter name '{fm.get('name')}' != file name '{sid}'")
                if not fm.get("description"):
                    err(f"{rel}: frontmatter has no description")
                contracts = {}
                for k in ("input", "output"):
                    p = fm.get(k)
                    if not p or not (ROOT / p).exists():
                        err(f"{rel}: frontmatter {k} '{p}' does not exist"); continue
                    contracts[k] = load_json(ROOT / p)
                if "## Definition of Done" not in md.read_text():
                    err(f"{rel}: no '## Definition of Done' section")
                d = fm.get("metadata")
                if not isinstance(d, dict):
                    err(f"{rel}: frontmatter has no metadata mapping"); continue
                missing = [k for k in META_KEYS if k not in d]
                if missing:
                    err(f"{rel}: metadata is missing {missing}"); continue
                d.setdefault("dakComponent", None)
                for k in ("consumes", "consumesOptional", "produces", "namedBy", "sopRefs"):
                    d[k] = d[k] or []
                if d.get("package") != pkg_dir.name or d.get("layer") != layer:
                    err(f"{rel}: metadata package/layer ({d.get('package')}/{d.get('layer')}) does not match its location")
                skills[sid] = {"def": d, "contracts": contracts, "layer": layer}

    def camel(t):
        parts = re.split(r"[.\-]", t)
        return parts[0] + "".join(x[:1].upper() + x[1:] for x in parts[1:])

    # ---- contracts
    for sid, s in skills.items():
        d = s["def"]
        for kind, sch in s["contracts"].items():
            if sch is None:
                continue
            where = f"{s['layer']}/schemas/skills/{sid}/{kind}.schema.json"
            if sch.get("$schema") != "http://json-schema.org/draft-07/schema#":
                err(f"{where}: $schema must be draft-07")
            if Draft7:
                try: Draft7.check_schema(sch)
                except jsonschema.SchemaError as e: err(f"{where}: invalid draft-07 schema: {e.message}")
            used = set(re.findall(r'"#/definitions/(\w+)"', json.dumps(sch)))
            for n in used:
                if n not in sch.get("definitions", {}):
                    err(f"{where}: $ref to missing definitions.{n}")
            for n, body in sch.get("definitions", {}).items():
                if n in common and body != common[n]:
                    err(f"{where}: definitions.{n} differs from schemas/common (copies must match)")
                if n not in used:
                    warn(f"{where}: definitions.{n} is not used")
        inp = s["contracts"].get("input")
        if inp:
            props, req = set(inp.get("properties", {})), set(inp.get("required", []))
            for t in d["consumes"]:
                if camel(t) not in props or camel(t) not in req:
                    err(f"{sid}: input contract must require '{camel(t)}' for consumed type {t}")
            for t in d["consumesOptional"]:
                if camel(t) not in props:
                    err(f"{sid}: input contract has no property '{camel(t)}' for optional type {t}")
        out = s["contracts"].get("output")
        if out and sorted(out.get("x-produces", [])) != sorted(d["produces"]):
            err(f"{sid}: output x-produces {out.get('x-produces')} != definition produces {d['produces']}")

    # ---- process map and dataflow
    pm = load_yaml(ROOT / "process/process-map.yaml") or {}
    external, types = pm.get("externalArtifactTypes", {}), pm.get("artifactTypes", {})
    producers = {}
    for sid, s in skills.items():
        for t in s["def"]["produces"]:
            producers.setdefault(t, []).append(sid)
    for t, info in types.items():
        if producers.get(t) != [info.get("producedBy")]:
            err(f"process-map artifactTypes.{t}: producedBy '{info.get('producedBy')}' but produced by {producers.get(t)}")
    for t in producers:
        if t not in types:
            err(f"artifact type '{t}' is produced but not listed in process-map artifactTypes")
    for sid, s in skills.items():
        for t in s["def"]["consumes"] + s["def"]["consumesOptional"]:
            if t not in external and t not in producers:
                err(f"{sid}: consumes '{t}', which no skill produces and is not an external type")
    tasks = pm.get("tasks", [])
    in_map = {}
    for e in tasks:
        for sid in e.get("skills", []):
            if sid not in skills:
                err(f"process-map {e.get('process')}/{e.get('task')}: unknown skill '{sid}'")
            in_map.setdefault(sid, set()).add((e.get("process"), e.get("task")))
        if e.get("task") is None and not e.get("proposedTaskName"):
            err(f"process-map {e.get('process')}: an entry without a task must have proposedTaskName")
    for sid, s in skills.items():
        want = {(n["process"], n["task"]) for n in s["def"]["namedBy"]}
        if want != in_map.get(sid, set()):
            err(f"{sid}: namedBy {sorted(want, key=str)} != process-map entries {sorted(in_map.get(sid, set()), key=str)}")
        if not want:
            err(f"{sid}: not used by any process task")

    # ---- dispatch
    disp = load_yaml(ROOT / "process/dak-component-dispatch.yaml") or {}
    for v, sid in {**disp.get("dispatch", {}), **disp.get("proposed", {})}.items():
        if sid not in skills:
            err(f"dak-component-dispatch {v}: unknown skill '{sid}'")
        elif v in disp.get("dispatch", {}) and skills[sid]["def"].get("dakComponent") != v:
            err(f"dak-component-dispatch {v}: skill '{sid}' declares dakComponent '{skills[sid]['def'].get('dakComponent')}'")

    # ---- helper scripts named in metadata
    for sid, s in skills.items():
        for p in s["def"].get("scripts") or []:
            if not (ROOT / p).exists():
                err(f"{sid}: metadata.scripts names '{p}', which does not exist")

    # ---- test cases (<Layer>/evals/<skill-id>/<case>/, skill-creator / `claude plugin eval` layout)
    cases_per_skill = {}
    for layer in LAYERS:
        for skill_dir in sorted((ROOT / layer / "evals").glob("*/")):
            sid = skill_dir.name
            if sid not in skills:
                err(f"{skill_dir.relative_to(ROOT)}: no skill named '{sid}'")
            for case in sorted(p for p in skill_dir.iterdir() if p.is_dir()):
                rel = case.relative_to(ROOT)
                cases_per_skill[sid] = cases_per_skill.get(sid, 0) + 1
                if not re.fullmatch(r"[a-z][a-z0-9-]*", case.name) or case.name in ("results", "mocks", "node_modules", "files", "true", "false", "null"):
                    err(f"{rel}: case name must be lowercase-with-hyphens and not a reserved name")
                prompt = case / "prompt.md"
                if not prompt.exists() or not re.match(r"^---\n.*?\n---\n\s*\S", prompt.read_text(), re.S):
                    err(f"{rel}: prompt.md must start with a settings block followed by the prompt")
                cy = case / "case.yaml"
                if not cy.exists():
                    err(f"{rel}: missing case.yaml")
                else:
                    text, c = cy.read_text(), load_yaml(cy) or {}
                    if not re.search(r'^schema_version:\s*["\']', text, re.M):
                        err(f"{rel}/case.yaml: schema_version must be a quoted string")
                    if c.get("name") != case.name:
                        err(f"{rel}/case.yaml: name '{c.get('name')}' != folder name '{case.name}'")
                    if (case / "files").is_dir():
                        script = ((c.get("context") or {}).get("scaffold_script"))
                        if not script or not (case / script).exists():
                            err(f"{rel}: has files/ but case.yaml context.scaffold_script does not name an existing script")
                graders = sorted((case / "graders").glob("*.md")) if (case / "graders").is_dir() else []
                if not graders:
                    err(f"{rel}: needs at least one grader in graders/")
                for g in graders:
                    if not re.match(r"^---\n(?=.*^type:)(?=.*^weight:).*?\n---\n\s*\S", g.read_text(), re.S | re.M):
                        err(f"{g.relative_to(ROOT)}: grader needs a header block with type and weight, then a statement")
    for sid, s in skills.items():
        if s["def"].get("status") in ("draft", "stable") and not cases_per_skill.get(sid):
            err(f"{sid}: status '{s['def']['status']}' needs at least one test case under {s['layer']}/evals/{sid}/")

    # ---- SOP coverage
    refs = [(r["file"], r["section"]) for s in skills.values() for r in s["def"]["sopRefs"]]
    for f, sec in REQUIRED_SOP:
        if not any(rf == f and rs.startswith(sec) for rf, rs in refs):
            err(f"SOP {f} {sec or '(page)'}: no skill references it")

    # ---- upstream (WHO smart-base)
    if not a.offline:
        for bpmn in sorted({e["bpmn"] for e in tasks}):
            text = up.get(bpmn)
            if text is None:
                warn(f"upstream {bpmn}: not on WHO smart-base main yet; task ids not checked")
                continue
            for e in tasks:
                if e["bpmn"] == bpmn and e.get("task") and f'id="{e["task"]}"' not in text:
                    err(f"upstream {bpmn}: no node with id '{e['task']}' (process-map {e['process']})")
        text = up.get(UPSTREAM_CONTRACT)
        if text is None:
            warn(f"upstream {UPSTREAM_CONTRACT}: not on WHO smart-base main yet; dakComponent enum not checked")
        else:
            enum = json.loads(text)["properties"]["dakComponent"]["enum"]
            missing = sorted(set(enum) - set(disp.get("dispatch", {})))
            extra = sorted(set(disp.get("dispatch", {})) - set(enum))
            if missing: err(f"dak-component-dispatch: upstream dakComponent values with no skill: {missing}")
            if extra: err(f"dak-component-dispatch: dispatch values not in upstream enum (move to 'proposed'): {extra}")
        text = up.get(UPSTREAM_OUTPUT)
        if text is None:
            warn(f"upstream {UPSTREAM_OUTPUT}: not on WHO smart-base main yet; L2 output compatibility not checked")
        elif Draft7:
            upstream_out = json.loads(text)
            sample = {"artifacts": [{"path": "input/dictionary/sample.xlsx", "type": "spreadsheet"}], "status": "draft",
                      "validationIssues": [{"severity": "info", "message": "sample", "location": "row 1"}]}
            for sid, s in skills.items():
                if s["layer"] != "L2" or not s["contracts"].get("output"):
                    continue
                inst = dict(sample)
                if s["def"].get("dakComponent"):
                    inst["dakComponent"] = s["def"]["dakComponent"]
                for label, sch in (("own", s["contracts"]["output"]), ("upstream l2-dak-authoring", upstream_out)):
                    problems = list(Draft7(sch).iter_errors(inst))
                    if problems:
                        err(f"{sid}: sample L2 output fails the {label} output contract: {problems[0].message}")

    for w_ in warnings: print(f"WARNING  {w_}")
    for e_ in errors: print(f"ERROR    {e_}")
    print(f"\n{len(skills)} skills · {len(errors)} error(s) · {len(warnings)} warning(s)")
    sys.exit(1 if errors or (a.strict and warnings) else 0)

if __name__ == "__main__":
    main()
