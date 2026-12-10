---
name: author-personas
description: >
  Define the human and system actors who use the digital system or take part in the care pathway, with their description, competencies and the essential interventions they perform. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-personas/input.schema.json
output: L2/schemas/skills/author-personas/output.schema.json
metadata:
  title: Author generic personas (DAK component 2)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: personas
  sgauthoringCode: SGAuthoring.Skills.AuthorPersonas
  sgauthoringProposed: false
  dakLogicalModel: GenericPersona
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Personas}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]
  consumes: [l1.guidelines, l2.health-interventions]
  consumesOptional: [commons.personas, l2.dependencies]
  produces: [l2.personas]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.2 Identify generic personas}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-personas

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Personas`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: personas` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `l2-component-edit-review`.

Author generic personas (DAK component 2). Define the human and system actors who use the digital system or take part in the care pathway, with their description, competencies and the essential interventions they perform.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-personas/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-personas/output.schema.json).

**In** (required):
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).
- `l2HealthInterventions` (`l2.health-interventions`): DAK component 1: health interventions, recommendations and DHIs (markdown/spreadsheet).

**In** (optional):
- `commonsPersonas` (`commons.personas`): Common Personas list (smart-base ActorDefinitions and the WHO Commons persona register).
- `l2Dependencies` (`l2.dependencies`): smart-base l2-dependency-choice output: the DAK assets reused, adapted or extended.

**Out:**
- `l2.personas`: DAK component 2: generic personas.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each persona has an id, a title, a description, competencies and the essential interventions it performs.
- [ ] Personas come from L1 task-shifting guidance, SME consultation or ground-truthing interviews, and the source is recorded.
- [ ] A persona that already exists in the Commons persona list is reused, not redefined.
- [ ] Human personas have an ISCO-08 code where one applies.
- [ ] Each persona has one name only, used the same way in every later component (not "Health Worker" in one place and "Health Care Worker" in another).

## Sources

- [l2_dak_authoring.md — 2.1.2 Identify generic personas](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorPersonas` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorPersonas.html))
- smart-base DAK logical model: [`GenericPersona`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/GenericPersona.fsh)
