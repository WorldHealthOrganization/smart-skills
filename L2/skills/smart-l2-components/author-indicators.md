---
name: author-indicators
description: >
  List the indicators that can be derived from routine point-of-service data, each with a numerator, a denominator and disaggregations defined over data dictionary elements. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-indicators/input.schema.json
output: L2/schemas/skills/author-indicators/output.schema.json
metadata:
  title: Author indicators and performance metrics (DAK component 8)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: indicators
  sgauthoringCode: SGAuthoring.Skills.AuthorIndicators
  sgauthoringProposed: false
  dakLogicalModel: ProgramIndicator
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_Indicators}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, indicator-extraction, l2-component-edit-review]
  consumes: [l2.data-dictionary, l1.guidelines]
  consumesOptional: [l1.kg]
  produces: [l2.indicators]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.5 List the indicators and performance metrics}
  - {file: l2_templates.md, section: Indicators template}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-indicators

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_Indicators`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: indicators` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `indicator-extraction`, `l2-component-edit-review`.

Author indicators and performance metrics (DAK component 8). List the indicators that can be derived from routine point-of-service data, each with a numerator, a denominator and disaggregations defined over data dictionary elements.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-indicators/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-indicators/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).

**In** (optional):
- `l1Kg` (`l1.kg`): The L1 knowledge graph produced upstream by smart-base recommendation-extraction (path to the graph).

**Out:**
- `l2.indicators`: DAK component 8: indicators and performance metrics (spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every indicator has an id, a definition, a numerator, a denominator and its disaggregations.
- [ ] Numerators, denominators and disaggregations use only data dictionary elements. Any that are missing go back to author-data-dictionary.
- [ ] Indicators can be derived from routine primary-care data ("collect once, use many"). Survey-only indicators are left out.
- [ ] Each indicator cites its source (L1 guideline or WHO indicator registry).

## Sources

- [l2_dak_authoring.md — 2.1.5.5 List the indicators and performance metrics](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Indicators template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorIndicators` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorIndicators.html))
- smart-base DAK logical model: [`ProgramIndicator`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/ProgramIndicator.fsh)
