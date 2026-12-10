---
name: author-actor-definitions
description: >
  Create an ActorDefinition for each DAK persona, reusing Commons personas, and a narrative page listing them. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-actor-definitions/input.schema.json
output: L3/schemas/skills/author-actor-definitions/output.schema.json
metadata:
  title: Author actor definitions
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorActorDefinitions
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.personas]
  consumesOptional: [commons.personas, l3.dependencies]
  produces: [l3.actor-definitions]
  sopRefs:
  - {file: l3_personas.md, section: Personas}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-actor-definitions

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author actor definitions. Create an ActorDefinition for each DAK persona, reusing Commons personas, and a narrative page listing them.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-actor-definitions/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-actor-definitions/output.schema.json).

**In** (required):
- `l2Personas` (`l2.personas`): DAK component 2: generic personas.

**In** (optional):
- `commonsPersonas` (`commons.personas`): Common Personas list (smart-base ActorDefinitions and the WHO Commons persona register).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.actor-definitions`: ActorDefinitions (input/fsh/actors) and persona narrative page.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each persona file follows the content and naming guidelines.
- [ ] Every persona is registered in, or proposed to, the Commons persona list. Exceptions are resolved before publication.
- [ ] Every innermost BPMN swimlane has a matching ActorDefinition.
- [ ] A narrative page lists the personas.

## Sources

- [l3_personas.md — Personas](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_personas.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorActorDefinitions` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorActorDefinitions.html))
- FHIR resources: ActorDefinition
