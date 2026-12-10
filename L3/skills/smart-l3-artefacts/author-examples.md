---
name: author-examples
description: >
  Create conformant example instances (Patient, Observation, …) for every definitional artifact, so the specification can be checked with the available tools. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-examples/input.schema.json
output: L3/schemas/skills/author-examples/output.schema.json
metadata:
  title: Author example instances
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorExamples
  sgauthoringProposed: true
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l3.profiles]
  consumesOptional: [l3.example-scenarios, l3.logical-models, l3.questionnaires, l3.dependencies]
  produces: [l3.examples]
  sopRefs:
  - {file: l3_examples.md, section: Examples}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-examples

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author example instances. Create conformant example instances (Patient, Observation, …) for every definitional artifact, so the specification can be checked with the available tools.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-examples/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-examples/output.schema.json).

**In** (required):
- `l3Profiles` (`l3.profiles`): FHIR profiles and extensions (input/fsh/profiles, input/fsh/extensions).

**In** (optional):
- `l3ExampleScenarios` (`l3.example-scenarios`): ExampleScenarios (input/fsh/scenarios).
- `l3LogicalModels` (`l3.logical-models`): FHIR logical models (input/fsh/models).
- `l3Questionnaires` (`l3.questionnaires`): Questionnaires and example QuestionnaireResponses.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.examples`: Example instances (input/fsh/examples).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every definitional artifact has at least one example.
- [ ] Examples conform to their profiles (no QA errors).
- [ ] Terminology in examples, even under example bindings, is defined as L3 ValueSets and CodeSystems.
- [ ] Examples go in the main package, or a separate package when there are many.

## Sources

- [l3_examples.md — Examples](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_examples.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorExamples` (**proposed**: not in smart-base's SGAuthoring catalogue yet)
- FHIR resources: (any example instance)
