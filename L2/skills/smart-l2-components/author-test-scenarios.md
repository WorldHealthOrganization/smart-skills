---
name: author-test-scenarios
description: >
  Write high-level test scenarios, with test data or test-data descriptors, that check a system behaves as the DAK's artifacts say. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-test-scenarios/input.schema.json
output: L2/schemas/skills/author-test-scenarios/output.schema.json
metadata:
  title: Author test scenarios (DAK component 9b)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorTestScenarios
  sgauthoringProposed: true
  dakLogicalModel: TestScenario
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: null}
  dependsOn: []
  consumes: [l2.personas, l2.functional-requirements, l2.decision-logic]
  consumesOptional: [l2.business-processes, l2.indicators, l2.scheduling-logic]
  produces: [l2.test-scenarios]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 'DAK components, 9. Test scenarios'}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-test-scenarios

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → **proposed task** (none yet) ·
> called alongside smart-base skill(s) none yet.

Author test scenarios (DAK component 9b). Write high-level test scenarios, with test data or test-data descriptors, that check a system behaves as the DAK's artifacts say.

> **Note.** No `l2-dak-authoring.bpmn` task authors test scenarios, and `dakComponent` has no value for them. The process map lists this skill against a proposed task.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-test-scenarios/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-test-scenarios/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2FunctionalRequirements` (`l2.functional-requirements`): DAK component 9a: functional requirements (spreadsheet).
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).

**In** (optional):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2Indicators` (`l2.indicators`): DAK component 8: indicators and performance metrics (spreadsheet).
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).

**Out:**
- `l2.test-scenarios`: DAK component 9b: test scenarios and test data descriptors.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each scenario names the persona (human or system) and the DAK artifact it checks (requirement, process, decision table, indicator).
- [ ] Each scenario has test data, or a descriptor a test-data generator can use.
- [ ] Every decision table has at least one scenario per rule outcome.

## Sources

- [l2_dak_authoring.md — DAK components, 9. Test scenarios](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorTestScenarios` (**proposed**: not in smart-base's SGAuthoring catalogue yet)
- smart-base DAK logical model: [`TestScenario`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/TestScenario.fsh)
