---
name: author-test-cases
description: >
  Create TestPlans, TestScripts and test data that check the decision logic, the measures and the CQL against expected results. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-test-cases/input.schema.json
output: L3/schemas/skills/author-test-cases/output.schema.json
metadata:
  title: Author test cases
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorTestCases
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l3.cql, l3.plan-definitions]
  consumesOptional: [l2.test-scenarios, l3.measures, l3.examples, l3.dependencies]
  produces: [l3.test-cases]
  sopRefs:
  - {file: l3_testing.md, section: Testing}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-test-cases

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author test cases. Create TestPlans, TestScripts and test data that check the decision logic, the measures and the CQL against expected results.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-test-cases/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-test-cases/output.schema.json).

**In** (required):
- `l3Cql` (`l3.cql`): CQL libraries (input/cql) and their Library resources.
- `l3PlanDefinitions` (`l3.plan-definitions`): PlanDefinitions / ActivityDefinitions for processes and decision tables, with example CarePlans.

**In** (optional):
- `l2TestScenarios` (`l2.test-scenarios`): DAK component 9b: test scenarios and test data descriptors.
- `l3Measures` (`l3.measures`): Measures, example MeasureReports and evaluation bundles.
- `l3Examples` (`l3.examples`): Example instances (input/fsh/examples).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.test-cases`: TestPlans, TestScripts and test data (input/testing).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every decision table and indicator has at least one TestPlan with test data and expected results.
- [ ] Every L2 test scenario maps to a TestPlan or TestScript.
- [ ] Test data validates against the IG's profiles.

## Sources

- [l3_testing.md — Testing](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_testing.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorTestCases` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorTestCases.html))
- FHIR resources: TestPlan, TestScript, Bundle (test data)
