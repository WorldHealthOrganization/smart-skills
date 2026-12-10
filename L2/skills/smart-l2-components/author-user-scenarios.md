---
name: author-user-scenarios
description: >
  Write illustrative narratives of how the personas interact with the system and with each other in typical (and some intricate) situations. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-user-scenarios/input.schema.json
output: L2/schemas/skills/author-user-scenarios/output.schema.json
metadata:
  title: Author user scenarios (DAK component 3)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: user-scenarios
  sgauthoringCode: SGAuthoring.Skills.AuthorUserScenarios
  sgauthoringProposed: false
  dakLogicalModel: UserScenario
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Personas}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]
  consumes: [l2.personas, l1.guidelines]
  consumesOptional: [l2.business-processes]
  produces: [l2.user-scenarios]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.3 Identify user scenarios}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-user-scenarios

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Personas`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: user-scenarios` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `l2-component-edit-review`.

Author user scenarios (DAK component 3). Write illustrative narratives of how the personas interact with the system and with each other in typical (and some intricate) situations.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-user-scenarios/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-user-scenarios/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).

**In** (optional):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.

**Out:**
- `l2.user-scenarios`: DAK component 3: user scenario narratives.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every actor in a scenario is a persona from component 2.
- [ ] Each typical interaction in the programme area (e.g. screening, diagnosis, treatment, reporting) is covered by at least one scenario.
- [ ] The order of activities in each scenario matches the business process workflows (checked again in streamline-dak).
- [ ] Every data element, decision, schedule and requirement a scenario mentions is recorded so the later components can pick it up.

## Sources

- [l2_dak_authoring.md — 2.1.3 Identify user scenarios](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorUserScenarios` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorUserScenarios.html))
- smart-base DAK logical model: [`UserScenario`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/UserScenario.fsh)
