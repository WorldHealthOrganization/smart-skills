---
name: validate-artifact-conformance
description: >
  Check every L3 resource against the CRMI, CPG, SDC and CQFM profiles its SOP requires. Use it when checking DAK or IG content before review, assembly or publication. WHO SMART Guidelines; stub, its steps are TODO.
input: QA/schemas/skills/validate-artifact-conformance/input.schema.json
output: QA/schemas/skills/validate-artifact-conformance/output.schema.json
metadata:
  title: Validate artifact conformance
  layer: QA
  package: smart-qa
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.ValidateArtifactConformance
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: CallActivity_L3Fhir}
  dependsOn: [l3-fhir-authoring]
  consumes: [ig.repository]
  consumesOptional: [qa.ig-qa-report]
  produces: [qa.conformance-report]
  sopRefs:
  - {file: validating_ig.md, section: Verify conformance with QA rules}
  - {file: checklist.md, section: L3 checklist}
  tags: [smart-guidelines, qa, qa]
  lifecycleStages: [validate]
---

# validate-artifact-conformance

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-qa` · Layer QA · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `CallActivity_L3Fhir` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`.

Validate artifact conformance. Check every L3 resource against the CRMI, CPG, SDC and CQFM profiles its SOP requires.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/validate-artifact-conformance/input.schema.json) and [`output.schema.json`](../../schemas/skills/validate-artifact-conformance/output.schema.json).

**In** (required):
- `igRepository` (`ig.repository`): The IG repository: sushi-config.yaml, index.config.json (contentTypes.dak) and input/ folders.

**In** (optional):
- `qaIgQaReport` (`qa.ig-qa-report`): Triaged IG Publisher QA report.

**Out:**
- `qa.conformance-report`: Per-resource profile conformance report.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every resource is checked against the Shareable profile, and active resources also against the Publishable profile.
- [ ] PlanDefinitions, Questionnaires, Libraries and Measures are also checked against their CPG, SDC, CQL and CQFM profiles.
- [ ] The report lists every resource with pass or fail and the profile it was checked against.

## Sources

- [validating_ig.md — Verify conformance with QA rules](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/validating_ig.md)
- [checklist.md — L3 checklist](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/checklist.md)
- SGAuthoring skill: `SGAuthoring.Skills.ValidateArtifactConformance` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.ValidateArtifactConformance.html))
