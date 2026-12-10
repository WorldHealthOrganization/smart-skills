---
name: author-questionnaires
description: >
  Create the data-capture Questionnaires from the logical models and their value sets, with example QuestionnaireResponses. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-questionnaires/input.schema.json
output: L3/schemas/skills/author-questionnaires/output.schema.json
metadata:
  title: Author questionnaires
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorQuestionnaires
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l3.logical-models, l3.valuesets]
  consumesOptional: [l3.structure-maps, l3.dependencies]
  produces: [l3.questionnaires]
  sopRefs:
  - {file: l3_forms.md, section: Forms}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-questionnaires

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author questionnaires. Create the data-capture Questionnaires from the logical models and their value sets, with example QuestionnaireResponses.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-questionnaires/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-questionnaires/output.schema.json).

**In** (required):
- `l3LogicalModels` (`l3.logical-models`): FHIR logical models (input/fsh/models).
- `l3Valuesets` (`l3.valuesets`): ValueSets (input/fsh/valuesets).

**In** (optional):
- `l3StructureMaps` (`l3.structure-maps`): StructureMaps and test bundle (input/maps).
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.questionnaires`: Questionnaires and example QuestionnaireResponses.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Questionnaires used with $extract carry the extension that points to their StructureMap.
- [ ] There are example QuestionnaireResponses, with the matching logical-model instance and the extracted FHIR resources.
- [ ] The build has no QA errors.
- [ ] Questionnaires conform to CRMIShareableQuestionnaire (or Publishable), CPGComputableQuestionnaire and SDCBaseQuestionnaire.

## Sources

- [l3_forms.md — Forms](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_forms.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorQuestionnaires` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorQuestionnaires.html))
- FHIR resources: Questionnaire, QuestionnaireResponse (example)
