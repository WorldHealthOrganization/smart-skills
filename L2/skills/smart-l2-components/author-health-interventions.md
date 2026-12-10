---
name: author-health-interventions
description: >
  Compile the health interventions, the recommendations and the digital health interventions the DAK covers, each traced back to its L1 source. This sets the DAK's scope. Use it when authoring or revising this DAK component, or when smart-base `l2-dak-authoring` is run for it. WHO SMART Guidelines; stub, its steps are TODO.
input: L2/schemas/skills/author-health-interventions/input.schema.json
output: L2/schemas/skills/author-health-interventions/output.schema.json
metadata:
  title: Author health interventions and recommendations (DAK component 1)
  layer: L2
  package: smart-l2-components
  status: stub
  dakComponent: null
  sgauthoringCode: SGAuthoring.Skills.AuthorHealthInterventions
  sgauthoringProposed: true
  dakLogicalModel: HealthInterventions
  namedBy:
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_L1Library}
  dependsOn: [dak-l1-library]
  consumes: [l1.guidelines, ref.uhc-interventions, ref.dhi-classification]
  consumesOptional: [l1.kg]
  produces: [l2.health-interventions]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.1 Identify health interventions and recommendations}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-health-interventions

> **Status: stub.** The contract and Definition of Done are set; the steps are TODO.
> Package `smart-l2-components` · Layer L2 · Named by `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_L1Library` ·
> called alongside smart-base skill(s) `dak-l1-library`.

Author health interventions and recommendations (DAK component 1). Compile the health interventions, the recommendations and the digital health interventions the DAK covers, each traced back to its L1 source. This sets the DAK's scope.

> **Note.** `l2-dak-authoring.dakComponent` has no `health-interventions` value. In `l2-dak-authoring.bpmn` component 1 goes in through `Task_L1Library` (smart-base skill `dak-l1-library`). This skill produces the component-1 content that `dak-l1-library` ingests. Upstream should decide whether to add an enum value.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-health-interventions/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-health-interventions/output.schema.json).

**In** (required):
- `l1Guidelines` (`l1.guidelines`): WHO L1 narrative guidelines, operational handbooks and other normative sources (citations or file paths).
- `refUhcInterventions` (`ref.uhc-interventions`): WHO UHC Compendium menu of interventions for the programme area.
- `refDhiClassification` (`ref.dhi-classification`): WHO Classification of digital interventions, services and applications in health (2nd ed.).

**In** (optional):
- `l1Kg` (`l1.kg`): The L1 knowledge graph produced upstream by smart-base recommendation-extraction (path to the graph).

**Out:**
- `l2.health-interventions`: DAK component 1: health interventions, recommendations and DHIs (markdown/spreadsheet).

## Steps

TODO: write the procedure, following the SOP's Activities section (see Sources).

## Definition of Done

- [ ] Every health intervention comes from the WHO UHC Compendium menu for the programme area.
- [ ] Every recommendation cites its L1 source (document, section, recommendation number).
- [ ] Digital health interventions use codes from the WHO Classification of digital interventions (2nd ed.).
- [ ] Out-of-scope interventions are listed with the reason, so the scope can be reviewed.

## Sources

- [l2_dak_authoring.md — 2.1.1 Identify health interventions and recommendations](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorHealthInterventions` (**proposed**: not in smart-base's SGAuthoring catalogue yet)
- smart-base DAK logical model: [`HealthInterventions`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/HealthInterventions.fsh)
