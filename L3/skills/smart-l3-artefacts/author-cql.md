---
name: author-cql
description: >
  Write the Concepts, Common, Config, Elements, Encounter/Indicator Elements and artifact-logic CQL libraries, and their FHIR Library resources. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-cql/input.schema.json
output: L3/schemas/skills/author-cql/output.schema.json
metadata:
  title: Author CQL libraries
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorCQL
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary, l2.decision-logic, l3.logical-models, l3.codesystems]
  consumesOptional: [l2.scheduling-logic, l2.indicators, commons.cql, l3.valuesets, l3.dependencies]
  produces: [l3.cql]
  sopRefs:
  - {file: l3_cql.md, section: CQL}
  - {file: l3_libraries.md, section: Libraries}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-cql

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author CQL libraries. Write the Concepts, Common, Config, Elements, Encounter/Indicator Elements and artifact-logic CQL libraries, and their FHIR Library resources.

> **Note.** Also covers the starter-kit Libraries SOP (Library resource metadata).

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-cql/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-cql/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l3LogicalModels` (`l3.logical-models`): FHIR logical models (input/fsh/models).
- `l3Codesystems` (`l3.codesystems`): CodeSystems (input/fsh/codesystems).

**In** (optional):
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).
- `l2Indicators` (`l2.indicators`): DAK component 8: indicators and performance metrics (spreadsheet).
- `commonsCql` (`commons.cql`): Common CQL libraries (FHIRHelpers, FHIRCommon, WHOCommon, …).
- `l3Valuesets` (`l3.valuesets`): ValueSets (input/fsh/valuesets).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.cql`: CQL libraries (input/cql) and their Library resources.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] CQL compiles without errors.
- [ ] Every input in the decision and scheduling tables has a CQL expression, and should have a concept in a CodeSystem.
- [ ] Every CQL library has a Library resource that states its type in a useContext slice.
- [ ] Libraries conform to CRMIShareableLibrary (or Publishable), CQLLibrary and CQLModule.
- [ ] Test cases exist and pass (handed to author-test-cases).

## Sources

- [l3_cql.md — CQL](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_cql.md)
- [l3_libraries.md — Libraries](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_libraries.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorCQL` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorCQL.html))
- FHIR resources: Library
