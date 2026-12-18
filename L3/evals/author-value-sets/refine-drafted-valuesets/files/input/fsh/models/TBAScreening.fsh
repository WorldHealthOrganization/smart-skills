// drafted by author-logical-models from TB DAK_core data dictionary.xlsx, tab "TB.A.Screening". Refine by hand, then run logical_models.py check.
Logical: TBAScreening
Title: "TB.A.Screening"
Description: "Data elements for the screening workflow"
* ^meta.profile[+] = "http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-shareablestructuredefinition"
* ^name = "TBAScreening"
* ^status = #draft
* ^experimental = true
* ^publisher = "World Health Organization (WHO)"
* uniqueClientId 1..1 Identifier "Unique client ID" "Unique identifier assigned to the client at registration, used to link all records for the same client across encounters and systems."
  * ^code[+] = TBConcepts#TB.A1.DE.1
* dateOfBirth 1..1 date "Date of birth" "Client's date of birth, as reported or documented at registration."
  * ^code[+] = TBConcepts#TB.A1.DE.2
  * ^comment = "Validation: Must not be after the date of registration (not in the future)."
* sex 1..1 Coding "Sex" "Sex of the client, recorded at registration; used for disaggregation of screening indicators."
  * ^code[+] = TBConcepts#TB.A1.DE.3
* sex from TB.A1.DE.3 (required)
* ageYears 1..1 integer "Age (years)" "Age of the client in completed years on the date of TB screening. Calculated from date of birth; used as an input to the screening decision and for indicator disaggregation."
  * ^code[+] = TBConcepts#TB.A1.DE.6
  * ^comment = "Calculation: Completed years between Date of birth (TB.A1.DE.2) and Date of TB screening (TB.A3.DE.8). Validation: Must be >= 0 and <= 120."
* hivStatus 1..1 Coding "HIV status" "Client's HIV status as known at the time of TB screening. People living with HIV are screened with a different algorithm, so this drives the screening decision."
  * ^code[+] = TBConcepts#TB.A2.DE.1
* hivStatus from TB.A2.DE.1 (required)
* householdContactOfAPersonWithTb 1..1 boolean "Household contact of a person with TB" "Whether the client lives in the same household as a person with TB. Household contacts are screened with a different algorithm, so this drives the screening decision."
  * ^code[+] = TBConcepts#TB.A2.DE.5
* tbSymptomsPresent 1..* Coding "TB symptoms present" "Which of the WHO four-symptom screen (W4SS) symptoms the client reports at the time of screening."
  * ^code[+] = TBConcepts#TB.A3.DE.1
* tbSymptomsPresent from TB.A3.DE.1 (required)
* screenPositiveForTb 1..1 boolean "Screen positive for TB" "Whether the client screened positive on the W4SS. Positive if any of the four symptoms is present. Determines referral for TB diagnostic evaluation and is counted in the monthly number screened positive."
  * ^code[+] = TBConcepts#TB.A3.DE.7
  * ^comment = "Calculation: True if TB symptoms present (TB.A3.DE.1) includes any of Current cough, Fever, Weight loss or Night sweats; otherwise False."
* dateOfTbScreening 1..1 date "Date of TB screening" "Date on which the TB symptom screen was performed. Used to count the number of people screened per month."
  * ^code[+] = TBConcepts#TB.A3.DE.8
  * ^comment = "Validation: Must not be in the future and must not be before Date of birth (TB.A1.DE.2)."
* dateOfReferralForTbDiagnosticEvaluation 0..1 date "Date of referral for TB diagnostic evaluation" "Date on which the client was referred for TB diagnostic evaluation. Its presence marks the client as referred for the monthly count of screen-positive clients referred."
  * ^code[+] = TBConcepts#TB.A4.DE.1
  * ^comment = "Conditional: Required if Screen positive for TB (TB.A3.DE.7) is True. Validation: Must not be before Date of TB screening (TB.A3.DE.8) and not in the future."
* referralFacility 0..1 Identifier "Referral facility" "Identifier of the health facility to which the client is referred for TB diagnostic evaluation."
  * ^code[+] = TBConcepts#TB.A4.DE.2
  * ^comment = "Conditional: Required if Screen positive for TB (TB.A3.DE.7) is True."
