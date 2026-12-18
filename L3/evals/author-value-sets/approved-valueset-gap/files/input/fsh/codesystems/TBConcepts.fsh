// drafted by author-logical-models from TB DAK_core data dictionary.xlsx; refine with author-code-systems
CodeSystem: TBConcepts
Title: "TB DAK concepts"
Description: "Data element identifiers from the TB DAK core data dictionary."
* ^status = #draft
* ^experimental = true
* ^publisher = "World Health Organization (WHO)"
* ^caseSensitive = true
* #TB.A1.DE.1 "Unique client ID" "Unique identifier assigned to the client at registration, used to link all records for the same client across encounters and systems."
* #TB.A1.DE.2 "Date of birth" "Client's date of birth, as reported or documented at registration."
* #TB.A1.DE.3 "Sex" "Sex of the client, recorded at registration; used for disaggregation of screening indicators."
* #TB.A1.DE.4 "Male" "Client is male."
* #TB.A1.DE.5 "Female" "Client is female."
* #TB.A1.DE.6 "Age (years)" "Age of the client in completed years on the date of TB screening. Calculated from date of birth; used as an input to the screening decision and for indicator disaggregation."
* #TB.A2.DE.1 "HIV status" "Client's HIV status as known at the time of TB screening. People living with HIV are screened with a different algorithm, so this drives the screening decision."
* #TB.A2.DE.2 "HIV positive" "Client is known to be living with HIV."
* #TB.A2.DE.3 "HIV negative" "Client has a documented negative HIV test result."
* #TB.A2.DE.4 "HIV status unknown" "Client's HIV status is not known (never tested or result not available)."
* #TB.A2.DE.5 "Household contact of a person with TB" "Whether the client lives in the same household as a person with TB. Household contacts are screened with a different algorithm, so this drives the screening decision."
* #TB.A3.DE.1 "TB symptoms present" "Which of the WHO four-symptom screen (W4SS) symptoms the client reports at the time of screening."
* #TB.A3.DE.2 "Current cough" "Client currently has a cough."
* #TB.A3.DE.3 "Fever" "Client reports fever."
* #TB.A3.DE.4 "Weight loss" "Client reports weight loss."
* #TB.A3.DE.5 "Night sweats" "Client reports night sweats."
* #TB.A3.DE.6 "None of the four symptoms" "Client reports none of the four W4SS symptoms. Cannot be selected together with any other value."
* #TB.A3.DE.7 "Screen positive for TB" "Whether the client screened positive on the W4SS. Positive if any of the four symptoms is present. Determines referral for TB diagnostic evaluation and is counted in the monthly number screened positive."
* #TB.A3.DE.8 "Date of TB screening" "Date on which the TB symptom screen was performed. Used to count the number of people screened per month."
* #TB.A4.DE.1 "Date of referral for TB diagnostic evaluation" "Date on which the client was referred for TB diagnostic evaluation. Its presence marks the client as referred for the monthly count of screen-positive clients referred."
* #TB.A4.DE.2 "Referral facility" "Identifier of the health facility to which the client is referred for TB diagnostic evaluation."
