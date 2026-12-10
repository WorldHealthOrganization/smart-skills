---
name: author-scheduling-logic
description: >
  Express the schedules for follow-up visits and services as DMN scheduling tables. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-scheduling-logic/input.schema.json
output: L2/schemas/skills/author-scheduling-logic/output.schema.json
---

# author-scheduling-logic

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Dmn`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: scheduling-logic` ·
> called alongside smart-base skill(s) `dmn-authoring`, `l2-component-edit-review`.

Author scheduling logic (DAK component 7). Express the schedules for follow-up visits and services as DMN scheduling tables.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-scheduling-logic/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-scheduling-logic/output.schema.json).

**In** (required):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).


**Out:**
- `l2.scheduling-logic`: DAK component 7: scheduling tables (DMN + spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each schedule follows DMN (same FEEL subset as the decision logic).
- [ ] Every input is an element in the data dictionary.
- [ ] Each schedule states the reminder or appointment it creates and cites its L1 source.
- [ ] If the health area has no scheduling logic, the DAK says so and gives the reason.

## Sources

- [l2_dak_authoring.md — 2.1.5.4 Develop the scheduling logic](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Scheduling logic template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorSchedulingLogic` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorSchedulingLogic.html))
- smart-base DAK logical model: [`DecisionSupportLogic`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/DecisionSupportLogic.fsh)
