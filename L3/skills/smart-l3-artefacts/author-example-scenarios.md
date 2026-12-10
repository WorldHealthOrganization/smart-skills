---
name: author-example-scenarios
description: >
  Turn each L2 user scenario into one or more FHIR ExampleScenarios that reference the example instances. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-example-scenarios/input.schema.json
output: L3/schemas/skills/author-example-scenarios/output.schema.json
metadata:
  title: Author example scenarios
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorExampleScenarios
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.user-scenarios, l3.actor-definitions]
  consumesOptional: [l3.examples, l3.plan-definitions, l3.questionnaires, l3.measures, l3.dependencies]
  produces: [l3.example-scenarios]
  sopRefs:
  - {file: l3_scenarios.md, section: Scenarios}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-example-scenarios

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author example scenarios. Turn each L2 user scenario into one or more FHIR ExampleScenarios that reference the example instances.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-example-scenarios/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-example-scenarios/output.schema.json).

**In** (required):
- `l2UserScenarios` (`l2.user-scenarios`): DAK component 3: user scenario narratives.
- `l3ActorDefinitions` (`l3.actor-definitions`): ActorDefinitions (input/fsh/actors) and persona narrative page.

**In** (optional):
- `l3Examples` (`l3.examples`): Example instances (input/fsh/examples).
- `l3PlanDefinitions` (`l3.plan-definitions`): PlanDefinitions / ActivityDefinitions for processes and decision tables, with example CarePlans.
- `l3Questionnaires` (`l3.questionnaires`): Questionnaires and example QuestionnaireResponses.
- `l3Measures` (`l3.measures`): Measures, example MeasureReports and evaluation bundles.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.example-scenarios`: ExampleScenarios (input/fsh/scenarios).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every L2 user scenario is covered by at least one ExampleScenario, at minimum its normal flow.
- [ ] ExampleScenarios reference example instances of profiles, decision tables, forms and indicators.
- [ ] The publisher reports no QA issues.
- [ ] The L2 author has reviewed them (handed to the edit/review pass).

## Sources

- [l3_scenarios.md — Scenarios](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_scenarios.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorExampleScenarios` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorExampleScenarios.html))
- FHIR resources: ExampleScenario
