---
name: author-code-systems
description: >
  Create the DAK's local CodeSystems (concepts with no external code) from the data dictionary and decision tables. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-code-systems/input.schema.json
output: L3/schemas/skills/author-code-systems/output.schema.json
metadata:
  title: Author code systems
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorCodeSystems
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary]
  consumesOptional: [l2.decision-logic, l2.scheduling-logic, commons.valuesets, l3.dependencies]
  produces: [l3.codesystems]
  sopRefs:
  - {file: l3_codesystems.md, section: CodeSystems}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-code-systems

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author code systems. Create the DAK's local CodeSystems (concepts with no external code) from the data dictionary and decision tables.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-code-systems/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-code-systems/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).

**In** (optional):
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).
- `commonsValuesets` (`commons.valuesets`): SMART common ValueSets and CodeSystems.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.codesystems`: CodeSystems (input/fsh/codesystems).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every concept the DAK needs that has no external code is in a CodeSystem.
- [ ] CodeSystems conform to CRMIShareableCodeSystem, or CRMIPublishableCodeSystem when active.
- [ ] The publisher reports no QA issues.

## Sources

- [l3_codesystems.md — CodeSystems](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_codesystems.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorCodeSystems` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorCodeSystems.html))
- FHIR resources: CodeSystem
