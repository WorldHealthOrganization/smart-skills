---
name: validate-dak-content
description: >
  Check one L2 component, or the whole assembled DAK, against its schema, its L1 sources and the other components, and produce an issue report and a list of questions for SMEs. Use it when checking DAK or IG content before review, assembly or publication. WHO SMART Guidelines; stub, its steps are TODO.
input: QA/schemas/skills/validate-dak-content/input.schema.json
output: QA/schemas/skills/validate-dak-content/output.schema.json
metadata:
  title: Validate DAK content
  layer: QA
  package: smart-qa
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.ValidateDAKContent
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Check}
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_AssembleDak}
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [content-validate, l3-readiness]
  consumes: [l2.data-dictionary, l2.business-processes]
  consumesOptional: [l2.personas, l2.user-scenarios, l2.decision-logic, l2.scheduling-logic, l2.indicators, l2.functional-requirements, l2.non-functional-requirements, l2.health-interventions, l2.test-scenarios, l1.guidelines, l2.streamline-report]
  produces: [qa.dak-validation-report]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.2 Validate DAK content with SMEs}
  - {file: l2_l3_overview.md, section: 'Going from L2 to L3: input verification'}
  tags: [smart-guidelines, qa, qa]
  lifecycleStages: [validate]
---

# validate-dak-content

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-qa` · Layer QA · Named by `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Check`; `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_AssembleDak`; `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `content-validate`, `l3-readiness`.

Validate DAK content. Check one L2 component, or the whole assembled DAK, against its schema, its L1 sources and the other components, and produce an issue report and a list of questions for SMEs.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/validate-dak-content/input.schema.json) and [`output.schema.json`](../../schemas/skills/validate-dak-content/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.

**In** (optional):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.
- `l2UserScenarios` (`l2.user-scenarios`): DAK component 3: user scenario narratives.
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).
- `l2Indicators` (`l2.indicators`): DAK component 8: indicators and performance metrics (spreadsheet).
- `l2FunctionalRequirements` (`l2.functional-requirements`): DAK component 9a: functional requirements (spreadsheet).
- `l2NonFunctionalRequirements` (`l2.non-functional-requirements`): DAK component 9a: non-functional requirements (spreadsheet).
- `l2HealthInterventions` (`l2.health-interventions`): DAK component 1: health interventions, recommendations and DHIs (markdown/spreadsheet).
- `l2TestScenarios` (`l2.test-scenarios`): DAK component 9b: test scenarios and test data descriptors.
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).
- `l2StreamlineReport` (`l2.streamline-report`): Cross-component streamlining findings (SOP 2.1.6).

**Out:**
- `qa.dak-validation-report`: DAK validation report (schema, L1 accuracy, cross-component consistency, L3 readiness).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every component given is checked against its smart-base DAK logical model (structure).
- [ ] Every cross-component reference resolves (persona names, activity ids, data element ids).
- [ ] Every finding has a severity, a location and the L1 citation it was checked against.
- [ ] Software-specific content is flagged.
- [ ] As the L2→L3 input check: the report says whether L2 is complete and consistent enough to start L3.

## Sources

- [l2_dak_authoring.md — 2.2 Validate DAK content with SMEs](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_l3_overview.md — Going from L2 to L3: input verification](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_l3_overview.md)
- SGAuthoring skill: `SGAuthoring.Skills.ValidateDAKContent` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.ValidateDAKContent.html))
