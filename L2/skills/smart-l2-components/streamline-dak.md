---
name: streamline-dak
description: >
  Run the cross-component checks in SOP 2.1.6 and propose refactorings: consistent personas, scenario/workflow alignment, repeated activities, duplicate data elements, tables that can be condensed, indicator inputs that are missing, and requirements that aren't linked. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/streamline-dak/input.schema.json
output: L2/schemas/skills/streamline-dak/output.schema.json
metadata:
  title: Streamline the DAK across components
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.ValidateDAKContent
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_AssembleDak}
  dependsOn: [content-validate]
  consumes: [l2.personas, l2.user-scenarios, l2.business-processes, l2.data-dictionary, l2.decision-logic, l2.indicators, l2.functional-requirements]
  consumesOptional: [l2.scheduling-logic, l2.non-functional-requirements, l2.health-interventions, l2.test-scenarios]
  produces: [l2.streamline-report]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.6 Streamline the content}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# streamline-dak

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_AssembleDak` ·
> called alongside smart-base skill(s) `content-validate`.

Streamline the DAK across components. Run the cross-component checks in SOP 2.1.6 and propose refactorings: consistent personas, scenario/workflow alignment, repeated activities, duplicate data elements, tables that can be condensed, indicator inputs that are missing, and requirements that aren't linked.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/streamline-dak/input.schema.json) and [`output.schema.json`](../../schemas/skills/streamline-dak/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2UserScenarios` (`l2.user-scenarios`): DAK component 3: user scenario narratives.
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l2Indicators` (`l2.indicators`): DAK component 8: indicators and performance metrics (spreadsheet).
- `l2FunctionalRequirements` (`l2.functional-requirements`): DAK component 9a: functional requirements (spreadsheet).

**In** (optional):
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).
- `l2NonFunctionalRequirements` (`l2.non-functional-requirements`): DAK component 9a: non-functional requirements (spreadsheet).
- `l2HealthInterventions` (`l2.health-interventions`): DAK component 1: health interventions, recommendations and DHIs (markdown/spreadsheet).
- `l2TestScenarios` (`l2.test-scenarios`): DAK component 9b: test scenarios and test data descriptors.

**Out:**
- `l2.streamline-report`: Cross-component streamlining findings (SOP 2.1.6).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every check listed in SOP 2.1.6 has a result: pass, or findings that name the components and ids involved.
- [ ] Each finding has a proposed fix and the skill that would make it (e.g. author-data-dictionary).
- [ ] No component is changed directly. Fixes go back through the component's own skill and its edit/review pass.

## Sources

- [l2_dak_authoring.md — 2.1.6 Streamline the content](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.ValidateDAKContent` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.ValidateDAKContent.html))
