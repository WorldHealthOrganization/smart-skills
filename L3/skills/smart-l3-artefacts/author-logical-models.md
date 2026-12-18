---
name: author-logical-models
description: >
  Turn a WHO SMART Guidelines DAK core data dictionary (the v2.1 workbook) into FHIR logical
  models in FSH: one model per dictionary tab, one element per data element with its WHO ID as
  ^code, cardinality from R/O/C, and list answers bound to ValueSets. Use it whenever someone
  asks to create, update or fix logical models, "LMs" or StructureDefinitions (kind=logical)
  for a DAK or SMART IG, to turn a data dictionary into FSH, or runs smart-base dak-l3-ig
  Task_MapL2 for the data dictionary, even if they only say "model the data elements in FHIR".
input: L3/schemas/skills/author-logical-models/input.schema.json
output: L3/schemas/skills/author-logical-models/output.schema.json
metadata:
  title: Author logical models
  layer: L3
  package: smart-l3-artefacts
  status: draft
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorLogicalModels
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary, ig.repository]
  consumesOptional: [commons.element-definitions, l3.dependencies, l3.codesystems, l3.valuesets]
  produces: [l3.logical-models]
  scripts: [L3/scripts/logical_models.py, L2/scripts/data_dictionary.py]
  sopRefs:
  - {file: l3_logicalmodels.md, section: Logical Models}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-logical-models

> **Status: draft.** Package `smart-l3-artefacts` · Layer L3 · Named by
> `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` · called alongside smart-base
> `l3-fhir-authoring` and `l2-dak-authoring`.

A logical model is the computable form of one page of the DAK data dictionary: the same data
elements, but as a FHIR StructureDefinition (`kind = logical`) that tools can check and later
L3 work can build on. Questionnaires collect data into it, StructureMaps transform it into
FHIR resources, profiles constrain those resources to match it, and CQL reads the same
elements by name. So the model must hold **every** data element in the dictionary, keep each
one's WHO ID, and stay faithful to its type, optionality and answer list. A missing or
mistyped element surfaces much later as a form that can't capture it or a decision that can't
read it.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-logical-models/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-logical-models/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): the v2.1 workbook, usually `input/dictionary/<DOMAIN> DAK_core data dictionary.xlsx`.
- `igRepository` (`ig.repository`): the IG folder with `sushi-config.yaml` and `input/fsh/`.

**In** (optional):
- `commonsElementDefinitions` (`commons.element-definitions`): WHO Commons element definitions to reuse.
- `l3Dependencies` (`l3.dependencies`): IG packages the build depends on, which may already hold models to reuse.
- `l3Codesystems` (`l3.codesystems`), `l3Valuesets` (`l3.valuesets`): CodeSystems and ValueSets already authored for this IG.

**Out:**
- `l3.logical-models`: `input/fsh/models/<Name>.fsh`, one per model, plus any ValueSets and concepts
  CodeSystem drafted for them, and a result object as the output contract describes.

## Steps

The helper script `L3/scripts/logical_models.py` lives in the smart-skills repository
(`../../scripts/logical_models.py` from this file). It imports `L2/scripts/data_dictionary.py`
and needs `openpyxl` and `pyyaml`. SUSHI (`npx fsh-sushi`) is optional and needs
packages.fhir.org.

### 1. Check the dictionary before modelling it

```bash
python L2/scripts/data_dictionary.py check "input/dictionary/TB DAK_core data dictionary.xlsx" --json
```

If it reports any `error`, **stop**. Return `status: draft`, no FSH, and the errors in
`validationIssues`, with one more `error` saying the dictionary must be fixed first (with
`author-data-dictionary`). Don't fix the workbook yourself and don't model around the problem.
Duplicate IDs, missing COVER entries and broken lists would become duplicate codes, missing
models and empty ValueSets in every later L3 artefact. The L2 owners need to see and fix them.

### 2. Look for models to reuse

Check `input/fsh/models/`, the commons element definitions and the `l3Dependencies` packages for
models that already cover some of the data, such as client registration or demographics.
- **Reuse as is** when it matches.
- **Specialise** (`Parent: <ExistingModel>`, then add or constrain elements) only when the two
  models are expected to stay alike. Inheritance couples your model to the parent's versions.
- Otherwise model it fresh, and say in the result which existing model you considered.

Never edit a model that came from a dependency.

### 3. Plan the models

The SOP rule is **one tab, one logical model**, named after the tab (`TB.A.Screening` →
`TBAScreening`, title "TB.A.Screening"). Depart from it only for a reason you can state:
- a very large tab may be split into functional blocks (lab report + specimen);
- elements that several models repeat (patient demographics) may move to a shared model, in its
  own file, that the others use as a type or parent.

`<DOMAIN>.Common` and `<DOMAIN>.Configuration` tabs with elements get their own models. Empty
tabs get none.

### 4. Draft with the script

```bash
python L3/scripts/logical_models.py draft "input/dictionary/TB DAK_core data dictionary.xlsx" --ig .
```

It applies the mechanical part of the SOP mapping:

| Dictionary | Logical model |
|---|---|
| one tab | one `Logical:` in `input/fsh/models/<TabWithoutDots>.fsh`, `Title` = tab, `Description` = the COVER description |
| Data element label | element name in camelCase (`hivStatus`) and `short` |
| Description and definition | `definition` |
| Data element ID | `^code[+] = <DOMAIN>Concepts#<ID>` |
| Data type | Boolean → boolean, String → string, Date → date, Time → time, DateTime → dateTime, ID → Identifier, Quantity → integer / decimal / Duration by subtype, Signature / Attachment as is, List → Coding |
| Optionality | R → `1..`, O and C → `0..`; "select all that apply" → `..*` |
| Explain conditionality, Calculation, Validation condition | `^comment` |
| List value rows | codes in the list's ValueSet (not elements) |

It also:
- reuses a ValueSet already in `input/fsh` whose name or id is the list's Data element ID, and
  otherwise drafts one in `input/fsh/valuesets/<ID>.fsh`;
- reuses the `<DOMAIN>Concepts` CodeSystem, adding any missing data element codes, and otherwise
  drafts it;
- binds lists `(required)` (change it with `--binding`);
- never overwrites an existing model file. To redo a model, delete or rename its file first.

It prints a JSON summary: files written, files skipped and coverage. Keep it for step 8.

### 5. Refine what needs judgement

The draft is a starting point. Read each model against the dictionary and fix these:
- **Names.** Make long or awkward names readable (`householdContactOfAPersonWithTb` →
  `householdTbContact`). They must stay camelCase and unique within the model. People will read
  them in CQL and StructureMaps for years.
- **Conditional elements.** The condition is in `^comment`. Where it can be computed from other
  elements in the same model ("required if HIV status is positive"), also add an `Invariant`
  with a FHIRPath expression and `obeys` it. Leave the comment too.
- **Binding strength.** Keep `required` for closed lists that every adopter must use (sex at
  birth for an indicator, W4SS symptoms). Use `extensible` or `preferred` for lists countries
  are expected to adapt (facility types, local test kits), as the SOP asks.
- **Structure.** Grouped elements (a "Functional grouping") may become a `BackboneElement` with
  children when they repeat together. Otherwise keep the model flat, as the dictionary is.
- **Types.** Override the mapping where the definition needs it. A referral facility the
  dictionary calls "ID" but describes as a name is a `string`. A free-text quantity with units
  is `Quantity`.

Keep the `^code` of every element. It is the link back to the dictionary.

### 6. ValueSets and the concepts CodeSystem

Use the ones already in the IG (`l3Valuesets`, `l3Codesystems`). The ones the script drafted
are flagged `drafted by author-logical-models` and have `^status = #draft`. `author-value-sets`
and `author-code-systems` refine them later, so mention each in the result. Don't add LOINC,
SNOMED or ICD codes to elements or ValueSets yourself. Mapping to external terminologies is
`map-concepts`' job and needs a terminologist.

### 7. Check, compile and fix

```bash
python L3/scripts/logical_models.py check --ig . --dictionary "input/dictionary/TB DAK_core data dictionary.xlsx" --json
npx -y fsh-sushi@3 .     # if available; needs packages.fhir.org
```

`check` covers the mechanical Definition of Done:
- one model per file, with Title and Description;
- every non-list-value data element (calculated ones included) is the `^code` of exactly one element;
- camelCase, unique names, each with short and definition;
- cardinality matches R/O/C and "select all";
- every C has a comment;
- every list is coded and bound to a ValueSet that holds its answer codes;
- codes exist in the CodeSystem;
- no `^version` (the publication process sets it).

A `model-tab` warning is fine when you split or shared a model on purpose.

Fix every `error`. If SUSHI runs, fix its errors too. If it can't run, say so in the result
rather than claiming it compiles.

### 8. Report

Return the result as the output contract describes:

```json
{
  "status": "ready-for-review",
  "artifacts": [
    {"path": "input/fsh/models/TBAScreening.fsh", "type": "fsh", "resourceType": "StructureDefinition",
     "canonical": "http://smart.who.int/tb/StructureDefinition/TBAScreening",
     "conformsTo": ["http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-shareablestructuredefinition"],
     "l2Sources": ["TB.A1.DE.1", "TB.A1.DE.2"], "description": "Logical model for dictionary tab TB.A.Screening"},
    {"path": "input/fsh/valuesets/TB.A2.DE.1.fsh", "type": "fsh", "resourceType": "ValueSet",
     "l2Sources": ["TB.A2.DE.1", "TB.A2.DE.2"], "description": "Drafted; refine with author-value-sets"}
  ],
  "coverage": {"covered": ["TB.A1.DE.1", "TB.A1.DE.2"], "uncovered": []},
  "validationIssues": [{"severity": "info", "location": "TB.Common", "message": "No model: tab has no data elements"}]
}
```

- **`coverage.covered`** lists every Data element ID now in a model or its ValueSets.
- **`coverage.uncovered`** lists any left out, each with a reason.
- **`status`** is `ready-for-review` only when `check` reports no errors (and SUSHI, when it
  ran, none either); otherwise use `draft` and include the remaining errors.
- **`validationIssues`** also notes whether SUSHI ran.

If the caller gives a path for the result, write the JSON there too.

## Definition of Done

- [ ] Each logical model is in its own file and follows the naming convention. Elements shared by several models (e.g. patient demographics) are in a separate file.
- [ ] Every data element in the DAK, calculated elements included, is in the logical model for its data dictionary page (`coverage` says so).
- [ ] Every element keeps its WHO data element ID as `^code`, has a camelCase name, a short and a definition, and cardinality that matches its optionality.
- [ ] Every list is a coded element bound to a ValueSet holding its answers. Binding strength suits how adaptable the list is. Drafted ValueSets and CodeSystem codes are flagged for refinement.
- [ ] Every conditional element states its condition (comment, and an invariant where it is computable).
- [ ] Every element has exactly one WHO SMART code, approved before final publication. Mappings to other semantic references come from `map-concepts`, not invented here.
- [ ] StructureDefinitions conform to CRMIShareableStructureDefinition (CRMIPublishableStructureDefinition when active), and no `version` is set.
- [ ] `logical_models.py check` reports no errors, and SUSHI compiles them when it is available.

## Sources

- [l3_logicalmodels.md — Logical Models](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_logicalmodels.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorLogicalModels` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorLogicalModels.html))
- smart-base profile [`SGLogicalModel`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/profiles/SGLogicalModel.fsh) (see the README's Upstream section on its `code[smart]` slice)
- [CRMI Shareable StructureDefinition](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-shareablestructuredefinition.html)
- [FSH reference](https://build.fhir.org/ig/HL7/fhir-shorthand/reference.html) and [SUSHI](https://fshschool.org)
- Informative example: [SMART Immunizations logical models](https://worldhealthorganization.github.io/smart-example-immz/artifacts.html#structures-logical-models)
