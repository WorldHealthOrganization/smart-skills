---
name: validate-l3-functionality
description: >
  Run the executable artifacts: $extract on Questionnaires and StructureMaps, CQL test cases, $apply on PlanDefinitions and $evaluate-measure on Measures, and compare each result with what is expected. Use it when checking DAK or IG content before review, assembly or publication. WHO SMART Guidelines; stub, its steps are TODO.
input: QA/schemas/skills/validate-l3-functionality/input.schema.json
output: QA/schemas/skills/validate-l3-functionality/output.schema.json
metadata:
  title: Validate L3 functionality
  layer: QA
  package: smart-qa
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.ValidateL3Functionality
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: CallActivity_L3Fhir}
  dependsOn: [l3-fhir-authoring]
  consumes: [l3.test-cases, ig.repository]
  consumesOptional: [l3.structure-maps, l3.measures, l3.plan-definitions, l3.cql]
  produces: [qa.functionality-report]
  sopRefs:
  - {file: validating_ig.md, section: Validating L3 artifact functionality}
  - {file: l3_testing.md, section: Testing}
  tags: [smart-guidelines, qa, qa]
  lifecycleStages: [validate]
---

# validate-l3-functionality

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-qa` · Layer QA · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `CallActivity_L3Fhir` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`.

Validate L3 functionality. Run the executable artifacts: $extract on Questionnaires and StructureMaps, CQL test cases, $apply on PlanDefinitions and $evaluate-measure on Measures, and compare each result with what is expected.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/validate-l3-functionality/input.schema.json) and [`output.schema.json`](../../schemas/skills/validate-l3-functionality/output.schema.json).

**In** (required):
- `l3TestCases` (`l3.test-cases`): TestPlans, TestScripts and test data (input/testing).
- `igRepository` (`ig.repository`): The IG repository: sushi-config.yaml, index.config.json (contentTypes.dak) and input/ folders.

**In** (optional):
- `l3StructureMaps` (`l3.structure-maps`): StructureMaps and test bundle (input/maps).
- `l3Measures` (`l3.measures`): Measures, example MeasureReports and evaluation bundles.
- `l3PlanDefinitions` (`l3.plan-definitions`): PlanDefinitions / ActivityDefinitions for processes and decision tables, with example CarePlans.
- `l3Cql` (`l3.cql`): CQL libraries (input/cql) and their Library resources.

**Out:**
- `qa.functionality-report`: Execution results of extraction, CQL, $apply and $evaluate-measure tests.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every TestPlan has been run, and its result recorded as pass, fail or skip with the reason.
- [ ] Every extraction map has been run on its example input, and the output compared with the expected resources.
- [ ] A missing tool or engine is reported as `skip`, never as a pass.

## Sources

- [validating_ig.md — Validating L3 artifact functionality](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/validating_ig.md)
- [l3_testing.md — Testing](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_testing.md)
- SGAuthoring skill: `SGAuthoring.Skills.ValidateL3Functionality` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.ValidateL3Functionality.html))
