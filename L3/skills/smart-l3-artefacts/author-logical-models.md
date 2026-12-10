---
name: author-logical-models
description: >
  Turn each page of the L2 data dictionary into a FHIR logical model (StructureDefinition, kind=logical), with value-set bindings and mappings to semantic references. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-logical-models/input.schema.json
output: L3/schemas/skills/author-logical-models/output.schema.json
metadata:
  title: Author logical models
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorLogicalModels
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.data-dictionary, ig.repository]
  consumesOptional: [commons.element-definitions, l3.dependencies]
  produces: [l3.logical-models]
  sopRefs:
  - {file: l3_logicalmodels.md, section: Logical Models}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-logical-models

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author logical models. Turn each page of the L2 data dictionary into a FHIR logical model (StructureDefinition, kind=logical), with value-set bindings and mappings to semantic references.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-logical-models/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-logical-models/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `igRepository` (`ig.repository`): The IG repository: sushi-config.yaml, index.config.json (contentTypes.dak) and input/ folders.

**In** (optional):
- `commonsElementDefinitions` (`commons.element-definitions`): Common element definitions / glossary (WHO Commons), for reuse in logical models.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.logical-models`: FHIR logical models (input/fsh/models).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Each logical model is in its own file and follows the naming convention. Elements shared by several models (e.g. patient demographics) are in a separate file.
- [ ] Every data element in the DAK, calculated elements included, is in the logical model for its data dictionary page.
- [ ] Every element has exactly one WHO SMART code, approved before final publication.
- [ ] Every element is mapped to the existing semantic references.
- [ ] StructureDefinitions conform to CRMIShareableStructureDefinition, or CRMIPublishableStructureDefinition when active.

## Sources

- [l3_logicalmodels.md — Logical Models](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_logicalmodels.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorLogicalModels` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorLogicalModels.html))
- FHIR resources: StructureDefinition (logical)
