# smart-skills

Agent skills for authoring **WHO SMART Guidelines**: the **L2** Digital Adaptation Kit (DAK) and the **L3** FHIR Implementation Guide, plus the QA checks around them.

The authoring process is a set of BPMN diagrams. Each task in a diagram calls one or more skills. Each skill has a fixed **input schema** and **output schema** (JSON Schema draft-07), so the output of one step can be checked as the input of the next.

> **Status: scaffold.** All 32 skills have their contract, process links and Definition of Done. Their step-by-step procedures are still `TODO`.

## How it fits with smart-base

The processes, and the coarse skills they name, are defined in [WorldHealthOrganization/smart-base](https://github.com/WorldHealthOrganization/smart-base). This repo supplies the **fine-grained skills** those steps need:

```
smart-base  L2/collab/processes/l2-dak-authoring.bpmn   (Process_L2Dak)
  Task_Personas / Task_Bpmn / Task_DataDict / Task_Indicators / Task_Dmn / Task_Terminology
    └─ call  l2-component-edit-review.bpmn (Task_Edit → Task_Check → stage → review)
         Task_Edit  ── smart-base `l2-dak-authoring` {dakComponent} ──►  smart-skills  L2/author-<component>
         Task_Check ──────────────────────────────────────────────────►  smart-skills  QA/validate-dak-content
  Task_AssembleDak ───────────────────────────────────────────────────►  streamline-dak, validate-dak-content

smart-base  L3/collab/processes/dak-l3-ig.bpmn          (Process_DakL3Ig)
  Task_MapL2 ─────────────────────────────────────────────────────────►  smart-skills  L3/author-* (16 skills)
  CallActivity_L3Fhir (fhir-harness l3-fhir-authoring: FSH → SUSHI → Publisher)
                     ─────────────────────────────────────────────────►  smart-skills  QA/run-qa-checks, validate-*
```

- [`process/process-map.yaml`](process/process-map.yaml) lists every BPMN task with the smart-base skills it names, the smart-skills skills it uses, and the artifact types it consumes and produces.
- [`process/dak-component-dispatch.yaml`](process/dak-component-dispatch.yaml) maps each value of smart-base `l2-dak-authoring`'s `dakComponent` input to the skill here that authors it.

The skill content is based on the SOPs in [WorldHealthOrganization/smart-ig-starter-kit](https://github.com/WorldHealthOrganization/smart-ig-starter-kit): `l2_dak_authoring.md` for L2, and the `l3_*.md` pages (Inputs / Outputs / Activities / Definition of Done) for L3. Every skill links to the SOP section it implements.

## Layout

The layout follows smart-base's layer/package convention, so its skill installer can pick these packages up:

```
<Layer>/skills/<package>/<skill-id>.md            the skill, with all its metadata in YAML frontmatter
<Layer>/skills/<package>/package-manifest.json    the package's skill list
<Layer>/schemas/skills/<skill-id>/input.schema.json
<Layer>/schemas/skills/<skill-id>/output.schema.json
schemas/common/                                   shared definitions, copied inline into each contract
process/process-map.yaml                          BPMN task → skills → artifact types
process/dak-component-dispatch.yaml               dakComponent value → skill
<Layer>/scripts/                                  helper scripts a skill runs (listed in its metadata.scripts)
<Layer>/evals/<skill-id>/<case>/                  test cases for a skill (prompt.md, case.yaml, graders/, files/)
scripts/validate_repo.py                          repository checks
.github/workflows/validate.yml                    runs the checks on every push and pull request
```

Skill files are edited by hand. Each starts as a `stub` and becomes `draft` once its procedure and test cases are written.

Each skill file starts with frontmatter like this:

```yaml
---
name: author-data-dictionary
description: >
  Define the data elements needed at each workflow activity, …
input: L2/schemas/skills/author-data-dictionary/input.schema.json
output: L2/schemas/skills/author-data-dictionary/output.schema.json
metadata:
  layer: L2
  package: smart-l2-components
  status: stub                     # stub → draft → stable
  dakComponent: data-dictionary
  sgauthoringCode: SGAuthoring.Skills.AuthorDataDictionary
  namedBy:                         # the smart-base BPMN tasks that call this skill
  - {process: Process_L2Dak, bpmn: smart-base/L2/collab/processes/l2-dak-authoring.bpmn, task: Task_DataDict}
  dependsOn: [l2-dak-authoring, l2-component-edit-review]   # smart-base skills
  consumes: [l2.business-processes]
  consumesOptional: [l1.guidelines, l2.dependencies, commons.element-definitions]
  produces: [l2.data-dictionary]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.2 Define the core data elements}
---
```

The top-level keys (`name`, `description`, `input`, `output`) are the ones smart-base's skill files use. Everything specific to this repo sits under `metadata:`. SOP files are in [`smart-ig-starter-kit/input/pagecontent/`](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/tree/main/input/pagecontent).

**Which files are YAML and which are JSON.** Everything written by hand is YAML: skill frontmatter and the two process files. The input/output contracts, `schemas/common` and `package-manifest.json` stay JSON, because those are the formats smart-base's skill installer and contract checks read.

## Skills

★ = an SGAuthoring code proposed here; it is not in smart-base's catalogue yet.

### L2: DAK components (`smart-l2-components`)

| Skill | `dakComponent` | BPMN task(s) | SGAuthoring code |
|---|---|---|---|
| [`author-business-processes`](L2/skills/smart-l2-components/author-business-processes.md) | `business-processes` | `Task_Bpmn`, `Task_Edit` | AuthorBusinessProcesses |
| [`author-data-dictionary`](L2/skills/smart-l2-components/author-data-dictionary.md) | `data-dictionary` | `Task_DataDict`, `Task_Edit` | AuthorDataDictionary |
| [`author-decision-logic`](L2/skills/smart-l2-components/author-decision-logic.md) | `decision-logic` | `Task_Dmn`, `Task_Edit` | AuthorDecisionLogic |
| [`author-functional-requirements`](L2/skills/smart-l2-components/author-functional-requirements.md) | `functional-requirements` | `Task_Indicators`, `Task_Edit` | AuthorFunctionalRequirements |
| [`author-health-interventions`](L2/skills/smart-l2-components/author-health-interventions.md) | – | `Task_L1Library` | AuthorHealthInterventions ★ |
| [`author-indicators`](L2/skills/smart-l2-components/author-indicators.md) | `indicators` | `Task_Indicators`, `Task_Edit` | AuthorIndicators |
| [`author-non-functional-requirements`](L2/skills/smart-l2-components/author-non-functional-requirements.md) | `non-functional-requirements` | `Task_Indicators`, `Task_Edit` | AuthorFunctionalRequirements |
| [`author-personas`](L2/skills/smart-l2-components/author-personas.md) | `personas` | `Task_Personas`, `Task_Edit` | AuthorPersonas |
| [`author-scheduling-logic`](L2/skills/smart-l2-components/author-scheduling-logic.md) | `scheduling-logic` | `Task_Dmn`, `Task_Edit` | AuthorSchedulingLogic |
| [`author-test-scenarios`](L2/skills/smart-l2-components/author-test-scenarios.md) | – | *(proposed)* | AuthorTestScenarios ★ |
| [`author-user-scenarios`](L2/skills/smart-l2-components/author-user-scenarios.md) | `user-scenarios` | `Task_Personas`, `Task_Edit` | AuthorUserScenarios |
| [`streamline-dak`](L2/skills/smart-l2-components/streamline-dak.md) | – | `Task_AssembleDak` | ValidateDAKContent |

### L3: FHIR artefacts (`smart-l3-artefacts`)

| Skill | Produces | BPMN task(s) | SGAuthoring code |
|---|---|---|---|
| [`author-actor-definitions`](L3/skills/smart-l3-artefacts/author-actor-definitions.md) | `l3.actor-definitions` | `Task_MapL2` | AuthorActorDefinitions |
| [`author-code-systems`](L3/skills/smart-l3-artefacts/author-code-systems.md) | `l3.codesystems` | `Task_MapL2` | AuthorCodeSystems |
| [`author-concept-maps`](L3/skills/smart-l3-artefacts/author-concept-maps.md) | `l3.conceptmaps` | `Task_MapL2` | AuthorConceptMaps |
| [`author-cql`](L3/skills/smart-l3-artefacts/author-cql.md) | `l3.cql` | `Task_MapL2` | AuthorCQL |
| [`author-example-scenarios`](L3/skills/smart-l3-artefacts/author-example-scenarios.md) | `l3.example-scenarios` | `Task_MapL2` | AuthorExampleScenarios |
| [`author-examples`](L3/skills/smart-l3-artefacts/author-examples.md) | `l3.examples` | `Task_MapL2` | AuthorExamples ★ |
| [`author-fhir-profiles`](L3/skills/smart-l3-artefacts/author-fhir-profiles.md) | `l3.profiles` | `Task_MapL2` | AuthorFHIRProfiles |
| [`author-fhir-requirements`](L3/skills/smart-l3-artefacts/author-fhir-requirements.md) | `l3.requirements` | `Task_MapL2` | AuthorFHIRRequirements |
| [`author-logical-models`](L3/skills/smart-l3-artefacts/author-logical-models.md) | `l3.logical-models` | `Task_MapL2` | AuthorLogicalModels |
| [`author-measures`](L3/skills/smart-l3-artefacts/author-measures.md) | `l3.measures` | `Task_MapL2` | AuthorMeasures |
| [`author-plan-definitions`](L3/skills/smart-l3-artefacts/author-plan-definitions.md) | `l3.plan-definitions` | `Task_MapL2` | AuthorPlanDefinitions |
| [`author-questionnaires`](L3/skills/smart-l3-artefacts/author-questionnaires.md) | `l3.questionnaires` | `Task_MapL2` | AuthorQuestionnaires |
| [`author-structure-maps`](L3/skills/smart-l3-artefacts/author-structure-maps.md) | `l3.structure-maps` | `Task_MapL2` | AuthorStructureMaps |
| [`author-test-cases`](L3/skills/smart-l3-artefacts/author-test-cases.md) | `l3.test-cases` | `Task_MapL2` | AuthorTestCases |
| [`author-value-sets`](L3/skills/smart-l3-artefacts/author-value-sets.md) | `l3.valuesets` | `Task_MapL2` | AuthorValueSets |
| [`map-concepts`](L3/skills/smart-l3-artefacts/map-concepts.md) | `l3.concept-mappings` | `Task_Terminology`, `Task_MapL2` | MapConcepts |

### QA (`smart-qa`)

| Skill | Produces | BPMN task(s) | SGAuthoring code |
|---|---|---|---|
| [`run-qa-checks`](QA/skills/smart-qa/run-qa-checks.md) | `qa.ig-qa-report` | `CallActivity_L3Fhir` | RunQAChecks |
| [`validate-artifact-conformance`](QA/skills/smart-qa/validate-artifact-conformance.md) | `qa.conformance-report` | `CallActivity_L3Fhir` | ValidateArtifactConformance |
| [`validate-dak-content`](QA/skills/smart-qa/validate-dak-content.md) | `qa.dak-validation-report` | `Task_Check`, `Task_AssembleDak`, `Task_MapL2` | ValidateDAKContent |
| [`validate-l3-functionality`](QA/skills/smart-qa/validate-l3-functionality.md) | `qa.functionality-report` | `CallActivity_L3Fhir` | ValidateL3Functionality |

Content review/approval, project management and L1 review are out of scope for this first pass.

## Contracts

- **Inputs** are named after the artifact types they take (`l2.data-dictionary` → `l2DataDictionary`), as arrays of `artifactRef`. A type listed under a skill's `consumes` is required; one under `consumesOptional` is not. Dependency choices use smart-base's `dependencyChoice` shape.
- **L2 outputs** are a superset of smart-base `l2-dak-authoring` output (`artifacts`, `status`, `validationIssues`, `stagingLinks`), so every result is also a valid `l2-dak-authoring` result.
- **L3 outputs** add `coverage`: which L2 items were realised and which were not, with reasons. This is what lets the SOP's "every … shall …" Definition-of-Done items be checked.
- **QA outputs** report `result` (`pass` / `fail` / `skip`) and `issues`, each assigned to the skill that owns the fix. A tool that is missing gives `skip`, never `pass`.
- Shared definitions are **copied inline**, as smart-base does, and must match [`schemas/common`](schemas/common) exactly. `l2Artifact`, `stagingLinks`, `dependencyChoice` and `dependencyRow` are copied verbatim from smart-base.

## Validating

```bash
pip install -r scripts/requirements.txt
python scripts/validate_repo.py
python L2/scripts/data_dictionary.py selftest
python L3/scripts/logical_models.py selftest
python L3/scripts/value_sets.py selftest
```

GitHub Actions runs these on every push and pull request (`.github/workflows/validate.yml`). It also compiles the logical models and value sets that the L3 self-tests produce with SUSHI (`npx fsh-sushi@3`), so the FSH the helper writes is known to build.

The script checks:
- the frontmatter (valid YAML with the required `metadata`) and the package manifests;
- that every schema is valid draft-07 and its inline copies match `schemas/common`;
- that every input a skill consumes is produced upstream or is an external type;
- that process-map entries agree with each skill's `metadata.namedBy`;
- that every starter-kit SOP section is covered;
- that every path in `metadata.scripts` exists, every test case is well formed, and every `draft` or `stable` skill has at least one test case;
- **against smart-base**: that BPMN task IDs exist, that every `dakComponent` value is dispatched, and that L2 outputs are valid against the upstream `l2-dak-authoring` output contract.

Use `--offline` to skip the smart-base checks, `--smart-base PATH` to use a local checkout, and `--strict` to fail on warnings.

## Writing a stub's procedure

1. Read the SOP section(s) under **Sources** in the skill file.
2. Replace `## Steps` with the procedure, written for an agent: explain why each step matters, and name the tools (SUSHI, IG Publisher, smart-base extractors).
3. Keep the input and output contracts as they are, or change them along with every skill that consumes the same artifact type.
4. Add test cases under `<Layer>/evals/<skill-id>/`, then set `metadata.status` to `draft` in its frontmatter. [`author-data-dictionary`](L2/skills/smart-l2-components/author-data-dictionary.md), with its helper [`L2/scripts/data_dictionary.py`](L2/scripts/data_dictionary.py) and [test cases](L2/evals/author-data-dictionary/), is the worked example for L2. [`author-logical-models`](L3/skills/smart-l3-artefacts/author-logical-models.md), with [`L3/scripts/logical_models.py`](L3/scripts/logical_models.py) and [test cases](L3/evals/author-logical-models/), is the one for L3: its script drafts the mechanical part from the L2 output and checks the result, and the skill covers the judgement. [`author-value-sets`](L3/skills/smart-l3-artefacts/author-value-sets.md) ([`value_sets.py`](L3/scripts/value_sets.py), [test cases](L3/evals/author-value-sets/)) picks up the value sets `author-logical-models` drafts: one skill's output is the next one's input.

## Upstream

This repo depends on these WorldHealthOrganization/smart-base files:

- `smart-base/L2/collab/processes/l2-dak-authoring.bpmn`, `l2-component-edit-review.bpmn`
- `smart-base/L3/collab/processes/dak-l3-ig.bpmn`
- `smart-base/L2/schemas/skills/l2-dak-authoring/input.schema.json` and `output.schema.json`
- `input/fsh/models/*.fsh` (DAK logical models) and the `SGAuthoring.Skills.*` Requirements

These arrive on smart-base `main` with WorldHealthOrganization/smart-base#340. Until then, `validate_repo.py` gives a warning instead of an error when they are missing.

Open questions:
1. L3 skills hand their output to fhir-harness's `l3-fhir-authoring` (`Process_L3Fhir`). Its source-model input contract hasn't been checked yet.
2. Should `health-interventions` and `test-scenarios` be proposed as new `dakComponent` values, and AuthorHealthInterventions, AuthorTestScenarios and AuthorExamples as new SGAuthoring codes?
3. Component 1 overlaps with smart-base `dak-l1-library` (`Task_L1Library`).
4. Which code system should a logical model's data element codes use? smart-base's `SGLogicalModel` profile requires a `code[smart]` slice fixed to `http://who.smart.codes/smart`, `dd_extractor.py` puts the dictionary's codes in a CodeSystem called `DAK`, and `author-logical-models` drafts a `<DOMAIN>Concepts` CodeSystem in the IG (the name its `--codesystem` option changes). Until this is settled the drafted models claim CRMI Shareable StructureDefinition but not `SGLogicalModel`.
5. Value sets here hold the DAK concept codes only; ICD-11, LOINC, SNOMED CT and other codes are meant to come in through ConceptMaps (`author-concept-maps`). The starter-kit value set SOP lists those code systems as preferred inside value sets, so this is a deliberate departure to confirm with the WHO terminology team.
