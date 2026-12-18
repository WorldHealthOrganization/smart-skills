---
name: author-value-sets
description: >
  Author the FHIR ValueSets (FSH) for every coded element of a WHO SMART Guidelines DAK: one
  per answer list in the core data dictionary, holding the DAK concept codes the logical models
  use, with CRMI Shareable and Computable metadata, checked against the dictionary and a
  terminology server. Use it whenever someone asks to create, refine, review or fix value sets
  or answer lists for a SMART IG, to finish the value sets author-logical-models drafted, or to
  check that every coded element has a valid value set, even if they only say "sort out the
  terminology for these lists".
input: L3/schemas/skills/author-value-sets/input.schema.json
output: L3/schemas/skills/author-value-sets/output.schema.json
metadata:
  title: Author value sets
  layer: L3
  package: smart-l3-artefacts
  status: draft
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorValueSets
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary, l3.codesystems]
  consumesOptional: [commons.valuesets, terminology.service, l3.dependencies, l3.logical-models]
  produces: [l3.valuesets]
  scripts: [L3/scripts/value_sets.py, L3/scripts/logical_models.py, L2/scripts/data_dictionary.py]
  sopRefs:
  - {file: l3_valuesets.md, section: ValueSets}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-value-sets

> **Status: draft.** Package `smart-l3-artefacts` · Layer L3 · Named by
> `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` · called alongside smart-base
> `l3-fhir-authoring` and `l2-dak-authoring`.

A value set is the list of answers a coded element allows. In a SMART IG one value set serves
the logical model, the profiles and the questionnaires, so a missing answer stops a form from
capturing it, a decision table from testing it, and an indicator from counting it. Each value
set must hold exactly the answers the L2 data dictionary defines, carry the metadata that lets
others reuse it, and contain only codes that exist and aren't deprecated.

**Codes: DAK codes only.** In this repository a value set holds the DAK concept codes
(`<DOMAIN>Concepts#<data element ID>`), the same codes the logical models use. Codes from
ICD-11, LOINC, SNOMED CT and other systems go in ConceptMaps (`author-concept-maps`, from
`map-concepts`), not in these value sets. This is a deliberate choice; the SOP's list of
preferred code systems is met through those ConceptMaps.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-value-sets/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-value-sets/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): the v2.1 workbook.
- `l3Codesystems` (`l3.codesystems`): the IG's concepts CodeSystem (`input/fsh/codesystems/<DOMAIN>Concepts.fsh`).

**In** (optional):
- `l3LogicalModels` (`l3.logical-models`): the logical models, whose bindings say which value set each coded element uses.
- `commonsValuesets` (`commons.valuesets`), `l3Dependencies` (`l3.dependencies`): value sets to reuse.
- `terminologyService` (`terminology.service`): a FHIR terminology server, e.g. `https://tx.fhir.org/r4`.

**Out:**
- `l3.valuesets`: `input/fsh/valuesets/*.fsh`, and a result object as the output contract describes.

## Steps

The helper script `L3/scripts/value_sets.py` lives in the smart-skills repository
(`../../scripts/value_sets.py` from this file). It reuses `logical_models.py` and
`L2/scripts/data_dictionary.py` and needs `openpyxl` and `pyyaml`.

### 1. Check the inputs

Run `python L2/scripts/data_dictionary.py check <workbook> --json`, and confirm the concepts
CodeSystem (`<DOMAIN>Concepts`) is under `input/fsh`.
- **The dictionary has errors:** stop. Return `status: draft`, write nothing, and pass the
  errors on: value sets built from a broken list are wrong in every artefact that binds them.
- **There is no CodeSystem:** stop. Return an `error` saying it must be authored first
  (`author-code-systems`, or `author-logical-models`, which drafts it). Don't write one
  yourself: the CodeSystem is another skill's product, and a second copy would give the same
  concept two homes.

### 2. List every coded element

Every `List - select one` and `List - select all that apply` element in the dictionary needs a
value set. If logical models exist, their bindings show which value set each one uses. Follow
those bindings rather than guessing by name.

### 3. Look for value sets to reuse

Check the IG, `commonsValuesets` and the `l3Dependencies` packages. Reuse a value set only when
its answers match the L2 list exactly. Reuse adds a dependency: changes in that package will
reach this IG.

### 4. Draft with the script

```bash
python L3/scripts/value_sets.py draft "input/dictionary/TB DAK_core data dictionary.xlsx" --ig .
```

For each list it finds the value set: the logical model's binding first, then one named after
the list's data element ID, then one that already holds all its answers. Then:

| What it finds | What it does |
|---|---|
| A value set drafted by `author-logical-models` (marked `drafted by author-logical-models`) | Rewrites it in place (same name, id and file, so bindings still resolve) with full metadata and one `* TBConcepts#<answer ID> "<label>"` rule per List value, in dictionary order |
| Any other value set (approved, shared or reused) | **Leaves it untouched**. Reports any answer it lacks as an `error` and extra codes as a `warning` |
| Nothing | Writes `input/fsh/valuesets/<list ID>.fsh` |

The metadata it writes:
- `Title` and `Description` from the dictionary;
- a FHIR-valid `^name` (`TBA2DE1HIVStatus`);
- `^status = #draft`, `^experimental = false`, `^immutable = false`, and `^publisher` from
  `sushi-config.yaml`;
- `meta.profile` for CRMI Shareable ValueSet, CRMI Computable ValueSet and smart-base
  `SGValueSet`;
- no `version`, which the publication process sets.

### 5. Refine what needs judgement

- **Approved value sets with a gap.** Don't edit them, even when the fix looks obvious (one
  missing answer). Other workflows may use them, and the terminology team owns them. Report
  the gap as an `error`, naming the value set, the missing answer and its ID, and say who
  needs to decide: the terminology team, or the L2 author if the answer should not be in the
  list.
- **Titles and descriptions.** Make them say what the list is for, so someone reusing it can
  tell.
- **Candidate common value sets.** Lists that other guidelines will need too (sex, yes / no /
  unknown, HIV status) are candidates for the WHO common value sets. Add an `info` issue
  proposing each.
- **Lists that mirror a FHIR required binding.** Sex vs `AdministrativeGender` is one example.
  Add an `info` issue for `author-concept-maps` (map the DAK codes) and
  `author-fhir-profiles` (the profile may need an extension if the L2 list is broader than
  FHIR's).

### 6. Don't add external codes

Leave ICD, LOINC and SNOMED codes out (see **Codes** above). If a value set you were given
already has some, keep them and let the check validate them.

### 7. Check, validate and compile

```bash
python L3/scripts/value_sets.py check --ig . --dictionary "input/dictionary/TB DAK_core data dictionary.xlsx" \
  --tx https://tx.fhir.org/r4 --json
npx -y fsh-sushi@3 .
```

The check covers:
- every list has a value set;
- every logical-model binding resolves;
- each value set holds all of its list's answers (extra codes are a warning);
- no draft marker is left;
- metadata and profiles are present;
- no `^version`;
- DAK codes exist in the CodeSystem;
- codes from other systems are valid and not inactive on the terminology server. SNOMED CT is
  a warning unless `--allow-snomed`, because it needs a licence.

If the terminology server can't be reached, drop `--tx` and say in the result that external
codes were not validated. Fix every `error` you're allowed to fix; the gaps in approved value
sets stay as reported errors.

### 8. Change tracking

If the IG has an earlier release, compare with it:

```bash
git diff --stat <last release tag> -- input/fsh/valuesets
```

List each changed value set in `validationIssues` (`info`, "changed since <tag>"), as the SOP
requires. Without a release, say so.

### 9. Report

Return the result as the output contract describes:

```json
{
  "status": "ready-for-review",
  "artifacts": [{"path": "input/fsh/valuesets/TB.A2.DE.1.fsh", "type": "fsh", "resourceType": "ValueSet",
                 "conformsTo": ["http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-shareablevalueset",
                                "http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-computablevalueset"],
                 "l2Sources": ["TB.A2.DE.1", "TB.A2.DE.2", "TB.A2.DE.3", "TB.A2.DE.4"],
                 "description": "Refined the value set drafted by author-logical-models for HIV status"}],
  "coverage": {"covered": ["TB.A1.DE.3", "TB.A2.DE.1", "TB.A3.DE.1"], "uncovered": []},
  "validationIssues": [{"severity": "info", "location": "TB.A1.DE.3", "message": "Sex: candidate common value set; mirrors FHIR AdministrativeGender, map in author-concept-maps"}]
}
```

- **`coverage.covered`** lists the data element IDs of the lists that now have a complete value
  set.
- **`coverage.uncovered`** lists the others, each with its reason.
- **`status`** is `ready-for-review` only when `check` reports no errors. A gap in an approved
  value set keeps it at `draft`.

If the caller gives a path for the result, write the JSON there too.

## Definition of Done

- [ ] Every coded element (every dictionary list) has a ValueSet, and every logical-model binding resolves to one.
- [ ] Each ValueSet holds exactly the answers its L2 list defines, as DAK concept codes that exist in the IG's CodeSystem. Gaps in approved value sets are reported, not patched.
- [ ] Any code from another system is valid and not deprecated on the terminology server; no SNOMED CT unless SNOMED CT is supported.
- [ ] ValueSets conform to CRMIShareableValueSet (CRMIPublishableValueSet when active) and CRMIComputableValueSet, with name and publisher (SGValueSet), and no `version`.
- [ ] Candidate common value sets are proposed, and value sets changed since the last release are listed.
- [ ] `value_sets.py check` reports no errors, and SUSHI compiles them when it is available.

## Sources

- [l3_valuesets.md — ValueSets](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_valuesets.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorValueSets` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorValueSets.html))
- smart-base profile [`SGValueSet`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/profiles/SGValueSet.fsh)
- [CRMI Shareable](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-shareablevalueset.html), [Publishable](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-publishablevalueset.html) and [Computable](https://hl7.org/fhir/uv/crmi/StructureDefinition-crmi-computablevalueset.html) ValueSet
- [tx.fhir.org](https://tx.fhir.org) (`CodeSystem/$validate-code`)
- Informative example: [SMART Immunizations value sets](https://worldhealthorganization.github.io/smart-example-immz/artifacts.html#terminology-value-sets)
