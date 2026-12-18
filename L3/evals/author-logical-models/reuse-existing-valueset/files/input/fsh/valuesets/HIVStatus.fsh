ValueSet: HIVStatus
Id: hiv-status
Title: "HIV status"
Description: "HIV status answers, shared by the TB and HIV workflows of this IG. Approved by the terminology team."
* ^status = #active
* ^experimental = false
* include TBConcepts#TB.A2.DE.2 "HIV positive"
* include TBConcepts#TB.A2.DE.3 "HIV negative"
* include TBConcepts#TB.A2.DE.4 "HIV status unknown"
