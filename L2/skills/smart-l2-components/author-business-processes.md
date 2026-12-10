---
name: author-business-processes
description: >
  Draw the overview of key business processes and one BPMN 2.0 workflow per process, with annotations, generic enough to hold across settings. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-business-processes/input.schema.json
output: L2/schemas/skills/author-business-processes/output.schema.json
metadata:
  title: Author generic business processes and workflows (DAK component 4)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: business-processes
  sgauthoringCode: SGAuthoring.Skills.AuthorBusinessProcesses
  sgauthoringProposed: false
  dakLogicalModel: BusinessProcessWorkflow
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Bpmn}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [bpmn-authoring, l2-component-edit-review]
  consumes: [l2.personas, l2.user-scenarios]
  consumesOptional: [l1.guidelines, l2.dependencies]
  produces: [l2.business-processes]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.4 Identify key business processes}
  - {file: l2_dak_authoring.md, section: 2.1.5.1 Draft generic business process workflow}
  - {file: l2_templates.md, section: BPMN tooling}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-business-processes

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Bpmn`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: business-processes` ·
> called alongside smart-base skill(s) `bpmn-authoring`, `l2-component-edit-review`.

Author generic business processes and workflows (DAK component 4). Draw the overview of key business processes and one BPMN 2.0 workflow per process, with annotations, generic enough to hold across settings.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-business-processes/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-business-processes/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2UserScenarios` (`l2.user-scenarios`): DAK component 3: user scenario narratives.

**In** (optional):
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).
- `l2Dependencies` (`l2.dependencies`): smart-base l2-dependency-choice output: the DAK assets reused, adapted or extended.

**Out:**
- `l2.business-processes`: DAK component 4: overview + per-process BPMN 2.0 files.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] There is one overview diagram of key processes and one workflow (.bpmn) per key process.
- [ ] Every file is BPMN 2.0 XML with Diagram Interchange: every shape has x/y, because a diagram without them renders blank.
- [ ] Every innermost swimlane is a persona from component 2, so it maps to an ActorDefinition.
- [ ] Workflows cover the common 80% and leave 20% for local adaptation. Setting-specific steps are taken out.
- [ ] Every activity has a stable id that the data dictionary, decision tables and requirements can refer to.

## Sources

- [l2_dak_authoring.md — 2.1.4 Identify key business processes](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_dak_authoring.md — 2.1.5.1 Draft generic business process workflow](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — BPMN tooling](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorBusinessProcesses` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorBusinessProcesses.html))
- smart-base DAK logical model: [`BusinessProcessWorkflow`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/BusinessProcessWorkflow.fsh)
