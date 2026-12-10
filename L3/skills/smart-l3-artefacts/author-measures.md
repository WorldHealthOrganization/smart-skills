---
name: author-measures
description: >
  Turn each L2 indicator into a FHIR Measure, with example MeasureReports and an evaluation bundle. Use it when turning L2 DAK content into these L3 FHIR artefacts (dak-l3-ig.bpmn, Task_MapL2). WHO SMART Guidelines; stub, its steps are TODO.
input: L3/schemas/skills/author-measures/input.schema.json
output: L3/schemas/skills/author-measures/output.schema.json
metadata:
  title: Author measures
  layer: L3
  package: smart-l3-artefacts
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorMeasures
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: Task_MapL2}
  dependsOn: [l3-fhir-authoring, l2-dak-authoring]
  consumes: [l2.indicators, l2.data-dictionary, l3.cql]
  consumesOptional: [l3.dependencies]
  produces: [l3.measures]
  sopRefs:
  - {file: l3_indicators.md, section: Indicators}
  tags: [smart-guidelines, l3, authoring]
  lifecycleStages: [author]
---

# author-measures

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l3-artefacts` · Layer L3 · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `Task_MapL2` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`, `l2-dak-authoring`.

Author measures. Turn each L2 indicator into a FHIR Measure, with example MeasureReports and an evaluation bundle.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-measures/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-measures/output.schema.json).

**In** (required):
- `l2Indicators` (`l2.indicators`): DAK component 8: indicators and performance metrics (spreadsheet).
- `l2DataDictionary` (`l2.data-dictionary`): DAK component 5: core data dictionary (spreadsheet per template v2.1).
- `l3Cql` (`l3.cql`): CQL libraries (input/cql) and their Library resources.

**In** (optional):
- `l3Dependencies` (`l3.dependencies`): smart-base l3-dependency-choice output: the IG packages the L3 build depends on.

**Out:**
- `l3.measures`: Measures, example MeasureReports and evaluation bundles.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every input variable is among the Measure's terms, and every term is in the data dictionary.
- [ ] There is at least one example MeasureReport, stating the conditions it holds under.
- [ ] A transaction Bundle has everything $evaluate-measure needs, example data included.
- [ ] Measures conform to CRMIShareableMeasure, to the profile for their scoring type, and, when active, should conform to CQFMPublishableMeasure.

## Sources

- [l3_indicators.md — Indicators](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l3_indicators.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorMeasures` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorMeasures.html))
- FHIR resources: Measure, MeasureReport (example), Bundle (evaluation)
