# TB screening: notes for the data dictionary (test fixture)

These notes are a simplified test fixture written for smart-skills evals. They paraphrase the
kind of content found in the WHO consolidated guidelines on tuberculosis, Module 2: screening
(2021) and its operational handbook; they are **not** quotations of WHO text.

## Process TB.A: TB screening at a health facility

**TB.A1 Register client.** The health worker registers the client with a unique client ID, the
client's date of birth and sex. Age in years is used by the screening decision and by the
reporting indicators; it is calculated from the date of birth.

**TB.A2 Record TB risk factors.** Record the client's HIV status (positive, negative or unknown)
and whether the client is a household contact of a person with TB. People living with HIV and
household contacts are screened with different algorithms, so these drive the screening decision.

**TB.A3 Screen for TB symptoms.** Screen with the WHO four-symptom screen (W4SS): current cough,
fever, weight loss and night sweats. Record which symptoms are present and the date of screening.
The screen is positive if any of the four symptoms is present. The number of people screened and
the number screened positive are reported monthly.

The screening app may show the health worker a coloured banner (green for screen negative, red
for screen positive) above the symptom list. The banner is only a display aid: it is computed
from the recorded symptoms and is not reported, audited or exchanged.

**TB.A4 Refer for TB diagnostic evaluation.** Clients who screen positive are referred for TB
diagnostic evaluation. Record the date of referral and the facility the client is referred to.
The number of screen-positive clients referred is reported monthly.
