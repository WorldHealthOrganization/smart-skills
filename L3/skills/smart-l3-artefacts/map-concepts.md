---
name: map-concepts
description: >
  Map DAK concepts to the WHO Commons dictionary, ICD-11, SNOMED CT and LOINC, and propose new Commons concepts. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/map-concepts/input.schema.json
output: L3/schemas/skills/map-concepts/output.schema.json
metadata:
  title: Map concepts to Commons and standard terminologies
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.MapConcepts
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Terminology}
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [terminology-management, l2-component-edit-review]
  consumes: [l2.data-dictionary]
  consumesOptional: [terminology.service, commons.element-definitions, l3.dependencies]
  produces: [l3.concept-mappings]
  sopRefs:
  - {file: semanticreferences.md, section: Semantic references}
  - {file: l3_conceptmaps.md, section: 'Inputs: terminology mappings'}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# map-concepts

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Terminology`; `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `terminology-management`, `l2-component-edit-review`.

Map concepts to Commons and standard terminologies. Map DAK concepts to the WHO Commons dictionary, ICD-11, SNOMED CT and LOINC, and propose new Commons concepts.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/map-concepts/input.schema.json) and [`output.schema.json`](../../schemas/skills/map-concepts/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).

**In** (optional):
- `terminologyService` (`terminology.service`): A FHIR terminology server for lookup, validation and mapping (e.g. tx.fhir.org, ICD-11 API).
- `commonsElementDefinitions` (`commons.element-definitions`): Common element definitions / glossary (WHO Commons), for reuse in logical models.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.concept-mappings`: Concept mapping table to Commons / ICD-11 / SNOMED CT / LOINC, plus Commons onboarding proposals.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every data element and value has a mapping to each target terminology, or is marked `no-map` with a reason.
- [ ] Every mapping has a relationship (equivalent, broader, narrower, related) and its source.
- [ ] Concepts missing from Commons are listed as onboarding proposals.

## Sources

- [semanticreferences.md — Semantic references](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/semanticreferences.md)
- [l3_conceptmaps.md — Inputs: terminology mappings](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_conceptmaps.md)
- SGAuthoring skill: `SGAuthoring.Skills.MapConcepts` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.MapConcepts.html))
