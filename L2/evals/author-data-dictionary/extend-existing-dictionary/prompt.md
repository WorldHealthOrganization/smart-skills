---
tags: [smart-skills, author-data-dictionary]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our TB DAK data dictionary (input/dictionary/TB DAK_core data dictionary.xlsx) already covers registration and HIV status for the screening process. The SMEs asked us to also capture, at the "Record TB risk factors" step, the date of the client's most recent HIV test and whether a client living with HIV is currently on antiretroviral therapy. Please add those to the existing dictionary without disturbing what's there, and write the result summary to result.json.

Input files: input/dictionary/TB DAK_core data dictionary.xlsx, input/business-processes/bpmn/tb-screening.bpmn
