---
name: author-functional-requirements
description: >
  List the functions the system needs to support each persona's tasks in the business processes. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-functional-requirements/input.schema.json
output: L2/schemas/skills/author-functional-requirements/output.schema.json
metadata:
  title: Author functional requirements (DAK component 9a)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: functional-requirements
  sgauthoringCode: SGAuthoring.Skills.AuthorFunctionalRequirements
  sgauthoringProposed: false
  dakLogicalModel: FunctionalRequirement
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Indicators}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]
  consumes: [l2.personas, l2.business-processes, l2.user-scenarios]
  consumesOptional: [l2.decision-logic, l2.scheduling-logic]
  produces: [l2.functional-requirements]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.6 Define the high-level functional and non-functional requirements}
  - {file: l2_templates.md, section: Functional and non-functional requirements template}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-functional-requirements

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Indicators`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: functional-requirements` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `l2-component-edit-review`.

Author functional requirements (DAK component 9a). List the functions the system needs to support each persona's tasks in the business processes.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-functional-requirements/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-functional-requirements/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2UserScenarios` (`l2.user-scenarios`): DAK component 3: user scenario narratives.

**In** (optional):
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).

**Out:**
- `l2.functional-requirements`: DAK component 9a: functional requirements (spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every requirement has a unique id and a user-story statement (as a <persona>, I want <capability>, so that <benefit>).
- [ ] Every requirement names one persona from component 2 and the business-process activity id it supports.
- [ ] Every capability the user scenarios mention is covered by a requirement.
- [ ] Requirements are software-neutral.

## Sources

- [l2_dak_authoring.md — 2.1.5.6 Define the high-level functional and non-functional requirements](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Functional and non-functional requirements template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorFunctionalRequirements` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorFunctionalRequirements.html))
- smart-base DAK logical model: [`FunctionalRequirement`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/FunctionalRequirement.fsh)
