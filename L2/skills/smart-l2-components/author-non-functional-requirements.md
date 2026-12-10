---
name: author-non-functional-requirements
description: >
  List the qualities the system needs (security, privacy, usability, performance, interoperability, …) for the DAK's scope. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-non-functional-requirements/input.schema.json
output: L2/schemas/skills/author-non-functional-requirements/output.schema.json
metadata:
  title: Author non-functional requirements (DAK component 9a)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: non-functional-requirements
  sgauthoringCode: SGAuthoring.Skills.AuthorFunctionalRequirements
  sgauthoringProposed: false
  dakLogicalModel: NonFunctionalRequirement
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Indicators}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]
  consumes: [l2.personas, l2.business-processes]
  consumesOptional: []
  produces: [l2.non-functional-requirements]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.6 Define the high-level functional and non-functional requirements}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-non-functional-requirements

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Indicators`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: non-functional-requirements` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `l2-component-edit-review`.

Author non-functional requirements (DAK component 9a). List the qualities the system needs (security, privacy, usability, performance, interoperability, …) for the DAK's scope.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-non-functional-requirements/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-non-functional-requirements/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.


**Out:**
- `l2.non-functional-requirements`: DAK component 9a: non-functional requirements (spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every requirement has a unique id, a category and a statement.
- [ ] Requirements cover at least security, privacy, usability and interoperability, or say why a category does not apply.
- [ ] Requirements are software-neutral and testable.

## Sources

- [l2_dak_authoring.md — 2.1.5.6 Define the high-level functional and non-functional requirements](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorFunctionalRequirements` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorFunctionalRequirements.html))
- smart-base DAK logical model: [`NonFunctionalRequirement`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/NonFunctionalRequirement.fsh)
