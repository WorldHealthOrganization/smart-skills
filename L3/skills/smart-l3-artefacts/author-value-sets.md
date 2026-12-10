---
name: author-value-sets
description: >
  Create a ValueSet for every coded element, checking every code against a terminology service. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-value-sets/input.schema.json
output: L3/schemas/skills/author-value-sets/output.schema.json
metadata:
  title: Author value sets
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorValueSets
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary, l3.codesystems]
  consumesOptional: [commons.valuesets, terminology.service, l3.dependencies]
  produces: [l3.valuesets]
  sopRefs:
  - {file: l3_valuesets.md, section: ValueSets}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-value-sets

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author value sets. Create a ValueSet for every coded element, checking every code against a terminology service.

> **Note.** Includes the review-terminology checks (valid, available, non-deprecated codes).

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-value-sets/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-value-sets/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l3Codesystems` (`l3.codesystems`): CodeSystems (input/fsh/codesystems).

**In** (optional):
- `commonsValuesets` (`commons.valuesets`): SMART common ValueSets and CodeSystems.
- `terminologyService` (`terminology.service`): A FHIR terminology server for lookup, validation and mapping (e.g. tx.fhir.org, ICD-11 API).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.valuesets`: ValueSets (input/fsh/valuesets).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every coded element in the L3 has a ValueSet.
- [ ] Every code comes from an available code system (no SNOMED CT unless SNOMED CT is supported) and is not deprecated.
- [ ] A value set that changed since the last release is flagged through change tracking.
- [ ] ValueSets conform to CRMIShareableValueSet (or Publishable) and CRMIComputableValueSet.

## Sources

- [l3_valuesets.md — ValueSets](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_valuesets.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorValueSets` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorValueSets.html))
- FHIR resources: ValueSet
