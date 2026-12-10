---
name: author-data-dictionary
description: >
  Author or extend a WHO SMART Guidelines DAK core data dictionary (DAK component 5): the
  data elements each business-process activity must store, with IDs, data types, list values,
  optionality and linkages, in the WHO v2.1 workbook that smart-base's extractor reads. Use it
  whenever someone asks to build, add to, fix or review a DAK data dictionary or "core data
  elements", turns a BPMN workflow and guideline text into data elements, or runs smart-base
  `l2-dak-authoring` with `dakComponent: data-dictionary`, even if they only say "what data do
  we need to collect for this workflow".
input: L2/schemas/skills/author-data-dictionary/input.schema.json
output: L2/schemas/skills/author-data-dictionary/output.schema.json
metadata:
  title: Author core data elements / data dictionary (DAK component 5)
  layer: L2
  package: smart-l2-components
  status: draft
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
  scripts: [L2/scripts/data_dictionary.py]
  sopRefs:
  - {file: l2_dak_authoring.md, section: 2.1.5.2 Define the core data elements}
  - {file: l2_templates.md, section: Core data dictionary template}
  tags: [smart-guidelines, l2, authoring]
  lifecycleStages: [author]
---

# author-data-dictionary

> **Status: draft.** Package `smart-l2-components` · Layer L2 · Named by
> `smart-base/L2/collab/processes/l2-dak-authoring.bpmn` → `Task_DataDict` and
> `l2-component-edit-review.bpmn` → `Task_Edit` · dispatched from `l2-dak-authoring` with
> `dakComponent: data-dictionary` · called alongside smart-base `l2-dak-authoring` and
> `l2-component-edit-review`.

The data dictionary lists every piece of data the digital system must **store** at each step
of the DAK's business processes. Every later component depends on it: decision tables and
scheduling logic use its elements as inputs, indicators count them, and at L3 each element
becomes part of a logical model, a profile or a value set. So the dictionary has to be
complete, its IDs stable, and every element tied to the workflow activity where it is
collected.

## Input and output

The contract is [`input.schema.json`](../../schemas/skills/author-data-dictionary/input.schema.json) and [`output.schema.json`](../../schemas/skills/author-data-dictionary/output.schema.json).

**In** (required):
- `l2BusinessProcesses` (`l2.business-processes`): the DAK's BPMN files (component 4).

**In** (optional):
- `l1Guidelines` (`l1.guidelines`): the WHO guidelines, handbooks and other sources being adapted.
- `l2Dependencies` (`l2.dependencies`): DAK assets being reused or adapted, including an existing data dictionary.
- `commonsElementDefinitions` (`commons.element-definitions`): WHO Commons element definitions to reuse.

**Out:**
- `l2.data-dictionary`: the workbook `input/dictionary/<DOMAIN> DAK_core data dictionary.xlsx`, and
  a result object as the output contract describes.

## Steps

The helper script `L2/scripts/data_dictionary.py` lives in the smart-skills repository
(`../../scripts/data_dictionary.py` from this file). It needs `openpyxl`.

### 1. Read the business processes first

List every activity in the BPMN files: its id, its name and its process. In a DAK these ids
are the Activity IDs (for example `TB.A3`: domain `TB`, process `A`, activity 3).

If there are no BPMN files, or they have no activities, **stop**. Return `status: draft`, no
workbook, and an `error` in `validationIssues` saying the business processes (component 4)
must be authored first. Do not make up activity IDs from the guideline text. Every later
component links to these IDs, and invented ones would have to be found and corrected
everywhere.

### 2. Plan the tabs

- One tab per business process, named `<DOMAIN>.<process letter>.<Process name>` (for example
  `TB.A.Screening`). The process letter is the letter in the activity ids.
- `<DOMAIN>.Common` for elements collected in several processes without a single home
  (body weight, for example).
- `<DOMAIN>.Configuration` for site or population settings (facility ID, local prevalence).

For a **new** dictionary, create the workbook with the script, so the header names match
the WHO v2.1 template exactly. smart-base's extractor finds columns by header name and
reads only the tabs listed on COVER:

```bash
python L2/scripts/data_dictionary.py init --domain TB --process A:Screening --process B:Diagnosis \
  --out "input/dictionary/TB DAK_core data dictionary.xlsx"
```

To **extend** an existing dictionary, open it and work in place. Keep its tabs, its column
order and every existing row and ID unchanged. Other components already point at those
IDs.

### 3. Find what must be stored, activity by activity

For each activity, list what the guideline and the workflow need captured there. Look for:
- inputs to decisions (who is eligible, which algorithm applies, screen positive or negative);
- inputs to schedules (dates that start the clock);
- numerators, denominators and disaggregations of the indicators the source mentions;
- data that is exchanged with other systems (referrals, results);
- data kept for audit (who did what, and when).

Then apply the template's **store-only rule**: an element goes in the dictionary only if it
must be stored for reporting, auditing, decision-support logic, scheduling, aggregation or
exchange. Leave out what is only shown on screen or only used along the way, such as banners,
colour codes, UI hints and intermediate counters. A value derived from other stored data (age
from date of birth) goes in only if a decision or indicator uses it, and then as a
**calculated** element with its formula in **Calculation**.

Record each element you leave out as a `validationIssues` entry with `severity: info`, the
element and the reason (for example "Screening result banner: display only, computed from
recorded symptoms; not stored"). A reviewer can then see the decision instead of wondering
whether it was missed.

### 4. Write each element

Fill the columns marked `*` on every row. For each element:

- **Activity ID / Activity name**: copied from the BPMN.
- **Data element ID**: `<Activity ID>.DE.<n>`, numbered from 1 within each tab. Common
  uses `<DOMAIN>.Comm.DE.<n>` and Configuration uses `<DOMAIN>.Config.DE.<n>`. When
  extending, continue from the highest existing number on that tab. Never renumber.
- **Data element label**: what an end user would recognise ("HIV status", "Date of
  referral"), including units where they apply ("Body weight (kg)").
- **Description and definition**: what the element means, precisely enough that two
  implementers would record the same thing.
- **Data type**: one of Boolean, String, Date, Time, DateTime, ID, Quantity, Signature,
  Attachment, List - select one, List - select all that apply, List value. Quantity also
  needs a **Quantity subtype**: Integer quantity, Decimal quantity or Duration.
- **Lists**: put each list's values on their own `List value` rows directly beneath it, with
  **List to include this data element in** set to the list's exact label. Prefer one list
  to a set of related booleans (four symptom booleans → one "select all that apply" list),
  because a list says the values belong together and is easier to bind to a value set at L3.
- **Optionality**: `R` required, `O` optional or `C` conditional. Every `C` gets a plain
  sentence in **Explain conditionality** ("Required if HIV status is positive or negative"),
  because L3 turns it into an invariant. List value rows leave Optionality blank.
- **Calculation / Validation condition**: fill these where the source gives a formula or a
  plausible range.
- **Functional grouping**: use it to group elements that a decision table or indicator
  uses together.

### 5. Link to the other components

Fill **Linkages to decision-support tables / scheduling logic tables / aggregate
indicators** only with IDs that already exist in those components. If they don't exist
yet, leave the cells blank and add an `info` issue naming the expected link ("TB.A3.DE.1
expected input to the screening decision table"). `streamline-dak` checks these links once
the other components are written.

### 6. Leave the terminology columns to the terminologist

The ICD-11, ICD-10, LOINC, ICHI, ICF, ATC and SNOMED GPS columns are filled in the separate
**Terminology bindings** step (`Task_Terminology`, skill `map-concepts`). Leave them
**blank**. "Not classifiable in …" is a finding, and only someone who has checked the code
system may write it; blank means nobody has checked yet. The one exception: copy a code
that the source or a reused dictionary already gives, with its relationship.

### 7. Check, fix and report

```bash
python L2/scripts/data_dictionary.py check "input/dictionary/TB DAK_core data dictionary.xlsx" \
  --bpmn input/business-processes/bpmn/*.bpmn --json
```

Fix every `error`, then run it again. The check covers the mechanical part of the Definition
of Done: COVER lists every tab, header names, required cells, ID notation and uniqueness,
list values, conditionality, Activity IDs that exist in the BPMN, and relationship values.
The rest you review yourself against the Definition of Done below: is everything needed
there, and is nothing UI-only there?

Return the result as the output contract describes:

```json
{
  "dakComponent": "data-dictionary",
  "status": "ready-for-review",
  "artifacts": [{"path": "input/dictionary/TB DAK_core data dictionary.xlsx", "type": "spreadsheet",
                 "description": "TB core data dictionary: 1 process tab, 14 data elements"}],
  "validationIssues": [{"severity": "info", "message": "Screening result banner left out: display only", "location": "TB.A3"}]
}
```

Use `ready-for-review` only when `check` reports no errors. Otherwise use `draft` and include
the remaining errors. If the caller gives a path for the result, write the JSON there as well.
The edit/review pass (`l2-component-edit-review`) then stages the workbook for a person to
review.

## Definition of Done

- [ ] The dictionary holds only data that must be stored for reporting, auditing, decision support, scheduling, aggregation or exchange. Each element left out is listed with its reason.
- [ ] Every element has a unique Data element ID in template notation, a label, a definition, a data type and optionality, and the Activity ID (from the BPMN) where it is collected.
- [ ] Coded elements are lists, with each value on its own `List value` row and its own ID. Related booleans are merged into lists where possible.
- [ ] Every `C` element explains its condition.
- [ ] Linkage columns name only IDs that exist. Expected links that don't exist yet are listed as issues.
- [ ] Terminology columns are blank unless a source supplied the mapping.
- [ ] `data_dictionary.py check --bpmn …` reports no errors.

## Sources

- [l2_dak_authoring.md — 2.1.5.2 Define the core data elements](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_dak_authoring.md)
- [l2_templates.md — Core data dictionary template](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/blob/main/input/pagecontent/l2_templates.md) ([v2.1 workbook](https://github.com/WorldHealthOrganization/smart-ig-starter-kit/raw/main/input/images/DAK_core%20data%20dictionary_template_v2.1.xlsx): READ ME tab)
- SGAuthoring skill: `SGAuthoring.Skills.AuthorDataDictionary` ([Requirements](https://smart.who.int/base/Requirements-SGAuthoring.Skills.AuthorDataDictionary.html))
- smart-base DAK logical model: [`CoreDataElement`](https://github.com/WorldHealthOrganization/smart-base/blob/main/input/fsh/models/CoreDataElement.fsh)
- smart-base readers of the workbook: `input/scripts/dd_extractor.py`, `smart-base/L2/scripts/dak-data-dictionary.ts`
