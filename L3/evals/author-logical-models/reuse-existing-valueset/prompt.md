---
tags: [smart-skills, author-logical-models]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Please generate the FSH logical models for our TB DAK data dictionary (input/dictionary/TB DAK_core data dictionary.xlsx) in this IG and summarise the result in result.json. Note that the IG already has some terminology in input/fsh: the TBConcepts code system and an HIV status value set that the terminology team approved, which other workflows also use.

Input files: input/dictionary/TB DAK_core data dictionary.xlsx, sushi-config.yaml, input/fsh/codesystems/TBConcepts.fsh, input/fsh/valuesets/HIVStatus.fsh
