---
name: author-concept-maps
description: >
  Create one ConceptMap per target code system named in the data dictionary's terminology mappings. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-concept-maps/input.schema.json
output: L3/schemas/skills/author-concept-maps/output.schema.json
---

# author-concept-maps

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author concept maps. Create one ConceptMap per target code system named in the data dictionary's terminology mappings.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-concept-maps/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-concept-maps/output.schema.json).

**In** (required):
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l3Codesystems` (`l3.codesystems`): CodeSystems (input/fsh/codesystems).

**In** (optional):
- `l3ConceptMappings` (`l3.concept-mappings`): Concept mapping table to Commons / ICD-11 / SNOMED CT / LOINC, plus Commons onboarding proposals.
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.conceptmaps`: ConceptMaps (input/fsh/conceptmaps).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] There is a ConceptMap for every target code system in the dictionary's terminology mappings.
- [ ] ConceptMaps conform to CRMIShareableConceptMap, or CRMIPublishableConceptMap when active.

## Sources

- [l3_conceptmaps.md — Concept Maps](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_conceptmaps.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorConceptMaps` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorConceptMaps.html))
- FHIR resources: ConceptMap
