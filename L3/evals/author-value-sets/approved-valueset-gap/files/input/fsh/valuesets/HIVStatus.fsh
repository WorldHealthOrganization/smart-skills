// Approved by the terminology team (2026-09). Shared with the HIV workflows of this IG; change only through terminology review.
ValueSet: HIVStatus
Id: hiv-status
Title: "HIV status"
Description: "HIV status of a client as recorded in WHO SMART Guidelines workflows."
* ^meta.profile[+] = "http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-shareablevalueset"
* ^meta.profile[+] = "http://hl7.org/fhir/uv/crmi/StructureDefinition/crmi-computablevalueset"
* ^meta.profile[+] = "http://smart.who.int/base/StructureDefinition/SGValueSet"
* ^name = "HIVStatus"
* ^status = #active
* ^experimental = false
* ^publisher = "World Health Organization (WHO)"
* TBConcepts#TB.A2.DE.2 "HIV positive"
* TBConcepts#TB.A2.DE.3 "HIV negative"
