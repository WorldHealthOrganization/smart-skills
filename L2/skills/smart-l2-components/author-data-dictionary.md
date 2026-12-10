---
name: author-data-dictionary
description: >
  Define the data elements needed at each workflow activity, with data types, value lists and terminology mappings, following the core data dictionary template. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-data-dictionary/input.schema.json
output: L2/schemas/skills/author-data-dictionary/output.schema.json
metadata:
  title: Author core data elements / data dictionary (DAK component 5)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: data-dictionary
  sgauthoringCode: SGAuthoring.Skills.AuthorDataDictionary
  sgauthoringProposed: false
  dakLogicalModel: CoreDataElement
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_DataDict}
  - {process: Process_L2ComponentEditReview, bpmn: smart-base/L2/collab/processes/l2-component-edit-review.bpmn, task: Task_Edit}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]
  consumes: [l2.business-processes]
  consumesOptional: [l1.guidelines, l2.dependencies, commons.element-definitions]
  produces: [l2.data-dictionary]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.2 Define the core data elements}
  - {file: l2_templates.md, section: Core data dictionary template}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-data-dictionary

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_DataDict`; `smart-base/L2/collab/processes/l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with `dakComponent: data-dictionary` ·
> called alongside smart-base skill(s) `l2-dak-authoring`, `l2-component-edit-review`.

Author core data elements / data dictionary (DAK component 5). Define the data elements needed at each workflow activity, with data types, value lists and terminology mappings, following the core data dictionary template.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-data-dictionary/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-data-dictionary/output.schema.json).

**In** (required):
- `l2BusinessProcesses` (`l2.business-processes`): DAK component 4: overview + per-process BPMN 2.0 files.

**In** (optional):
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).
- `l2Dependencies` (`l2.dependencies`): smart-base l2-dependency-choice output: the DAK assets reused, adapted or extended.
- `commonsElementDefinitions` (`commons.element-definitions`): Common element definitions / glossary (WHO Commons), for reuse in logical models.

**Out:**
- `l2.data-dictionary`: DAK component 5: core data dictionary (spreadsheet per template v2.1).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] The dictionary holds only data that must be stored for reporting, auditing, decision support, scheduling, aggregation or exchange. UI-only fields are left out.
- [ ] Every element has a unique id, a label, a description, a data type and cardinality, and the business-process activity id where it is collected.
- [ ] Coded elements list their allowed values, each with its own id.
- [ ] Terminology mappings (ICD-11, ICD-10, LOINC, SNOMED CT, ICHI, ICF) are recorded where they exist.
- [ ] There are no duplicate elements, and groups of related booleans are merged into list elements where possible.

## Sources

- [l2_dak_authoring.md — 2.1.5.2 Define the core data elements](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Core data dictionary template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorDataDictionary` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorDataDictionary.html))
- smart-base DAK logical model: [`CoreDataElement`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/CoreDataElement.fsh)
