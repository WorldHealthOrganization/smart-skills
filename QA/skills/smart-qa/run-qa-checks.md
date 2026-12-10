---
name: run-qa-checks
description: >
  Run SUSHI and the IG Publisher, read qa.html / qa.json, and sort the errors and warnings by owning skill. Use it when checking DAK or IG content before review, assembly or publication. WHO SMART Guidelines; stub, its steps are TODO.
input: QA/schemas/skills/run-qa-checks/input.schema.json
output: QA/schemas/skills/run-qa-checks/output.schema.json
metadata:
  title: Run IG Publisher QA checks
  layer: QA
  package: smart-qa
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.RunQAChecks
  sgauthoringProposed: false
  dakLogicalModel: null
  namedBy:
  - {process: Process_DakL3Ig, bpmn: smart-base/L3/collab/processes/dak-l3-ig.bpmn, task: CallActivity_L3Fhir}
  dependsOn: [l3-fhir-authoring]
  consumes: [ig.repository]
  consumesOptional: []
  produces: [qa.ig-qa-report]
  sopRefs:
  - {file: qa_check.md, section: QA check}
  - {file: validating_ig.md, section: Verify conformance with QA rules}
  tags: [smart-guidelines, qa, qa]
  lifecycleStages: [validate]
---

# run-qa-checks

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-qa` · Layer QA · Named by `smart-base/L3/collab/processes/dak-l3-ig.bpmn` → `CallActivity_L3Fhir` ·
> called alongside smart-base skill(s) `l3-fhir-authoring`.

Run IG Publisher QA checks. Run SUSHI and the IG Publisher, read qa.html / qa.json, and sort the errors and warnings by owning skill.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/run-qa-checks/input.schema.json) and [`output.schema.json`](../../schemas/skills/run-qa-checks/output.schema.json).

**In** (required):
- `igRepository` (`ig.repository`): The IG repository: sushi-config.yaml, index.config.json (contentTypes.dak) and input/ folders.


**Out:**
- `qa.ig-qa-report`: Triaged IG Publisher QA report.

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] SUSHI and the IG Publisher ran with the same flags as smart-base's ghbuild.yml, and their versions are recorded.
- [ ] Every QA error is assigned to the L3 skill that owns the resource, or marked as a known template issue.
- [ ] Suppressions in ignoreWarnings.txt are listed with their reasons.

## Sources

- [qa_check.md — QA check](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/qa_check.md)
- [validating_ig.md — Verify conformance with QA rules](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/validating_ig.md)
- SGAuthoring skill: `SGAuthoring.Skills.RunQAChecks` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.RunQAChecks.html))
