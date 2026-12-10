---
name: author-fhir-profiles
description: >
  Create the profiles, extensions and constraints needed so that every data element that is exchanged, or used in a decision, workflow or indicator, maps onto base FHIR resources. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-fhir-profiles/input.schema.json
output: L3/schemas/skills/author-fhir-profiles/output.schema.json
metadata:
  title: Author FHIR profiles and extensions
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorFHIRProfiles
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l3.logical-models, ig.repository]
  consumesOptional: [commons.profiles, l3.valuesets, l3.dependencies]
  produces: [l3.profiles]
  sopRefs:
  - {file: l3_profiles.md, section: Profiles}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-fhir-profiles

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author FHIR profiles and extensions. Create the profiles, extensions and constraints needed so that every data element that is exchanged, or used in a decision, workflow or indicator, maps onto base FHIR resources.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-fhir-profiles/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-fhir-profiles/output.schema.json).

**In** (required):
- `l3LogicalModels` (`l3.logical-models`): FHIR logical models (input/fsh/models).
- `igRepository` (`ig.repository`): The IG repository: sushi-config.yaml, index.config.json (contentTypes.dak) and input/ folders.

**In** (optional):
- `commonsProfiles` (`commons.profiles`): Common profiles and extensions from IG dependencies (e.g. SMART base, commons clinical encounter).
- `l3Valuesets` (`l3.valuesets`): ValueSets (input/fsh/valuesets).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.profiles`: FHIR profiles and extensions (input/fsh/profiles, input/fsh/extensions).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each profile is in its own file and follows the naming convention. Its constraints can sit in the same FSH file.
- [ ] Every profile is valid.
- [ ] Every data element that is exchanged, or used in a decision, workflow or indicator, is covered by at least one profile.
- [ ] Every profile has one example instance (handed to author-examples).
- [ ] StructureDefinitions conform to CRMIShareableStructureDefinition, or CRMIPublishableStructureDefinition when active.

## Sources

- [l3_profiles.md — Profiles](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_profiles.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorFHIRProfiles` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorFHIRProfiles.html))
- FHIR resources: StructureDefinition (constraint), StructureDefinition (extension)
