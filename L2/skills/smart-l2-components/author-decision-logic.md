---
name: author-decision-logic
description: >
  Turn the L1 decision rules into DMN decision tables with inputs, outputs, triggers and annotations. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-decision-logic/input.schema.json
output: L2/schemas/skills/author-decision-logic/output.schema.json
metadata:
  title: Author decision-support logic (DAK component 6)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: decision-logic
  sgauthoringCode: SGAuthoring.Skills.AuthorDecisionLogic
  sgauthoringProposed: false
  dakLogicalModel: DecisionSupportLogic
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Dmn}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [dmn-authoring, l2-component-edit-review]
  consumes: [l2.business-processes, l2.data-dictionary, l1.guidelines]
  consumesOptional: [l1.kg]
  produces: [l2.decision-logic]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.3 Develop the decision-support logic}
  - {file: l2_templates.md, section: Decision-support logic template}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-decision-logic

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Dmn`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: decision-logic` ·
> called alongside smart-base skill(s) `dmn-authoring`, `l2-component-edit-review`.

Author decision-support logic (DAK component 6). Turn the L1 decision rules into DMN decision tables with inputs, outputs, triggers and annotations.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-decision-logic/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-decision-logic/output.schema.json).

**In** (required):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).

**In** (optional):
- `l1Kg` (`l1.kg`): The L1 knowledge graph produced upstream by smart-base recommendation-extraction (path to the graph).

**Out:**
- `l2.decision-logic`: DAK component 6: decision tables (DMN + spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each decision table follows DMN and keeps to the FEEL subset smart-base's interpreter supports (any, literals, comparisons, one-of). Ranges, not() and function calls are refused when loaded.
- [ ] Each table has 10 inputs or fewer. Larger tables are split.
- [ ] Every input and output is an element in the data dictionary.
- [ ] Every table names its trigger (the business-process activity id) and cites the L1 recommendation it implements.

## Sources

- [l2_dak_authoring.md — 2.1.5.3 Develop the decision-support logic](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Decision-support logic template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorDecisionLogic` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorDecisionLogic.html))
- smart-base DAK logical model: [`DecisionSupportLogic`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/DecisionSupportLogic.fsh)
