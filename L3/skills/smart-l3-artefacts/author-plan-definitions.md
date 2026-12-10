---
name: author-plan-definitions
description: >
  Create workflow PlanDefinitions for the business processes, and recommendation and strategy PlanDefinitions and ActivityDefinitions for the decision tables. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-plan-definitions/input.schema.json
output: L3/schemas/skills/author-plan-definitions/output.schema.json
metadata:
  title: Author plan definitions (processes and decision tables)
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorPlanDefinitions
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.business-processes, l2.decision-logic, l3.cql, l3.actor-definitions]
  consumesOptional: [commons.business-processes, l2.scheduling-logic, l3.dependencies]
  produces: [l3.plan-definitions]
  sopRefs:
  - {file: l3_processes.md, section: Processes}
  - {file: l3_decisiontables.md, section: Decision Tables}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-plan-definitions

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author plan definitions (processes and decision tables). Create workflow PlanDefinitions for the business processes, and recommendation and strategy PlanDefinitions and ActivityDefinitions for the decision tables.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-plan-definitions/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-plan-definitions/output.schema.json).

**In** (required):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.
- `l2DecisionLogic` (`l2.decision-logic`): DAK component 6: decision tables (DMN + spreadsheet).
- `l3Cql` (`l3.cql`): CQL libraries (input/cql) and their Library resources.
- `l3ActorDefinitions` (`l3.actor-definitions`): ActorDefinitions (input/fsh/actors) and persona narrative page.

**In** (optional):
- `commonsBusinessProcesses` (`commons.business-processes`): Business Process repository (reusable L3 process PlanDefinitions).
- `l2SchedulingLogic` (`l2.scheduling-logic`): DAK component 7: scheduling tables (DMN + spreadsheet).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.plan-definitions`: PlanDefinitions / ActivityDefinitions for processes and decision tables, with example CarePlans.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every business process has a PlanDefinition (type workflow-definition) with name, title and description, one action per activity node (title, description, persona participant), and relatedAction links that prefer before-start.
- [ ] Every decision table has a PlanDefinition conforming to CPGRecommendationDefinition. Strategies conform to CPGStrategyDefinition.
- [ ] Every decision table has a Requirements resource that points to it, and every parameter is in the data dictionary.
- [ ] There is an example CarePlan for each decision PlanDefinition, and $apply gives the same result.
- [ ] PlanDefinitions conform to CRMIShareablePlanDefinition, or CRMIPublishablePlanDefinition when active.

## Sources

- [l3_processes.md — Processes](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_processes.md)
- [l3_decisiontables.md — Decision Tables](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_decisiontables.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorPlanDefinitions` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorPlanDefinitions.html))
- FHIR resources: PlanDefinition, ActivityDefinition, CarePlan (example)
