---
name: author-structure-maps
description: >
  Write StructureMaps that extract FHIR resources from QuestionnaireResponses or logical-model instances, with a test bundle. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-structure-maps/input.schema.json
output: L3/schemas/skills/author-structure-maps/output.schema.json
metadata:
  title: Author structure maps
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorStructureMaps
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l3.logical-models, l3.profiles]
  consumesOptional: [l3.questionnaires, l3.dependencies]
  produces: [l3.structure-maps]
  sopRefs:
  - {file: l3_structuremaps.md, section: Structure Maps}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-structure-maps

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author structure maps. Write StructureMaps that extract FHIR resources from QuestionnaireResponses or logical-model instances, with a test bundle.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-structure-maps/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-structure-maps/output.schema.json).

**In** (required):
- `l3LogicalModels` (`l3.logical-models`): FHIR logical models (input/fsh/models).
- `l3Profiles` (`l3.profiles`): FHIR profiles and extensions (input/fsh/profiles, input/fsh/extensions).

**In** (optional):
- `l3Questionnaires` (`l3.questionnaires`): Questionnaires and example QuestionnaireResponses.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.structure-maps`: StructureMaps and test bundle (input/maps).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Maps compile and pass publisher validation with no QA errors. Group names have no spaces.
- [ ] Every extraction map has been tested and turns its input into the intended resources.
- [ ] Every mapped element and group is tested.
- [ ] Every dependency (SDC, base profiles, logical models) is in the IG or its dependencies.

## Sources

- [l3_structuremaps.md — Structure Maps](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_structuremaps.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorStructureMaps` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorStructureMaps.html))
- FHIR resources: StructureMap, Bundle (test)
