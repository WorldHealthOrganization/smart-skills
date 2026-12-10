---
name: author-fhir-requirements
description: >
  Create FHIR Requirements resources (SGRequirements) for every functional and non-functional requirement, linked to personas and processes. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-fhir-requirements/input.schema.json
output: L3/schemas/skills/author-fhir-requirements/output.schema.json
metadata:
  title: Author FHIR Requirements
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorFHIRRequirements
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.functional-requirements, l2.non-functional-requirements, l3.actor-definitions, l3.plan-definitions]
  consumesOptional: [l3.dependencies]
  produces: [l3.requirements]
  sopRefs:
  - {file: l3_requirements.md, section: Requirements}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-fhir-requirements

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author FHIR Requirements. Create FHIR Requirements resources (SGRequirements) for every functional and non-functional requirement, linked to personas and processes.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-fhir-requirements/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-fhir-requirements/output.schema.json).

**In** (required):
- `l2FunctionalRequirements` (`l2.functional-requirements`): DAK component 9a: functional requirements (spreadsheet).
- `l2NonFunctionalRequirements` (`l2.non-functional-requirements`): DAK component 9a: non-functional requirements (spreadsheet).
- `l3ActorDefinitions` (`l3.actor-definitions`): ActorDefinitions (input/fsh/actors) and persona narrative page.
- `l3PlanDefinitions` (`l3.plan-definitions`): PlanDefinitions / ActivityDefinitions for processes and decision tables, with example CarePlans.

**In** (optional):
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.requirements`: FHIR Requirements resources (SGRequirements).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every requirement is linked to a persona (ActorDefinition).
- [ ] Every functional requirement links to its business process and should have an activity id.
- [ ] Every requirement has a unique id, a title and a user-story description (capability and benefit, per SGUserStory).

## Sources

- [l3_requirements.md — Requirements](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_requirements.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorFHIRRequirements` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorFHIRRequirements.html))
- FHIR resources: Requirements
