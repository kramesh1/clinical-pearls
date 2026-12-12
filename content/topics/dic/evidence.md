# Disseminated intravascular coagulation on rounds

Evidence checked 2026-12-12

## Teaching scope

Five minutes for adult inpatient learners. Apply the 2025 overt DIC score in septic shock, then use bleeding severity and the suspected component deficit to guide support. Trauma, obstetric hemorrhage and acute promyelocytic leukemia require setting-specific protocols.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `isth` | [Iba et al. Updated definition and scoring of DIC. Journal of Thrombosis and Haemostasis, 2025.](https://doi.org/10.1016/j.jtha.2025.03.038) | Table 1. D-dimer above 7× assay ULN gives 3 points. Platelets below 50 × 10⁹/L or PT prolongation ≥6 seconds each gives 2 points. Fibrinogen above 1 g/L gives no point. Score ≥5 supports overt DIC with a compatible trigger. |
| `bsh` | [British Society for Haematology guideline on DIC diagnosis and management.](https://b-s-h.org.uk/guidelines/guidelines/guidelines-for-the-diagnosis-and-management-of-disseminated-intravascular-coagulation) | Supports serial testing, prioritizing treatment of the trigger, platelets below 50 × 10⁹/L with bleeding or high bleeding risk, and FFP with bleeding and prolonged PT/aPTT. Describes severe fibrinogen deficiency below 1 g/L persisting despite FFP for fibrinogen concentrate or cryoprecipitate. |
| `sepsis` | [Surviving Sepsis Campaign adult guidance, 2026.](https://www.sccm.org/clinical-resources/guidelines/guidelines/surviving-sepsis-campaign-international-guidelines-for-management-of-sepsis-and-septic-shock-2026) | Antimicrobial initiation in shock and early source control for an identified source that needs intervention. |
| `harmonized` | [Wada et al. Harmonized DIC guidance. Journal of Thrombosis and Haemostasis, 2013.](https://doi.org/10.1111/jth.12155) | Component support in active bleeding or high bleeding risk. Low-quality evidence for component thresholds. Reassess component needs and follow local policy. |
| `abdel` | [Abdel-Wahab et al. Plasma and mildly abnormal coagulation. Transfusion, 2006.](https://pubmed.ncbi.nlm.nih.gov/16934060/) | 121 patients had baseline INR 1.1–1.85 and follow-up within eight hours. Median fall 0.07. Observational data on laboratory response. |
| `muller` | [Müller et al. Plasma before ICU procedures. Transfusion, 2015.](https://pubmed.ncbi.nlm.nih.gov/24912653/) | 81 nonbleeding patients randomized to 12 mL/kg plasma or no plasma before procedures. INR fell below 1.5 in 54% of patients receiving plasma. The trial ended early and did not establish its bleeding noninferiority conclusion. |

[Holland and Brooks](https://pubmed.ncbi.nlm.nih.gov/16753596/) modeled assay-detectable change per unit at a starting INR around 1.7 in adults, rather than establishing a post-transfusion INR floor. For product content use the [AABB Circular](https://www.aabb.org/news-resources/resources/circular-of-information). [FIBRES](https://doi.org/10.1001/jama.2019.17312) studied cardiac surgery, and [CRYOSTAT-2](https://doi.org/10.1001/jama.2023.21019) studied empiric cryoprecipitate in trauma. [AABB/ICTMG platelet guidance](https://pubmed.ncbi.nlm.nih.gov/40440268/) separately addresses nonbleeding consumptive thrombocytopenia and procedure-specific thresholds.

## Searches and screening

- **Local leads.** December 10 DIC chalk talk and Curbsiders `rg -in 'disseminated intravascular coagulation|\bDIC\b|cryoprecipitate|thrombocytopenia' curbsiders_trial_repo/data/processed/{primary_study_teaching_cards,teaching_pearls}.csv`. The original notes also cite Curbsiders #291 for falling platelets and #358 for oncologic emergencies.
- **PubMed seeds.** `40216223[pmid] OR 23379279[pmid] OR 16934060[pmid] OR 24912653[pmid] OR 16753596[pmid]`.
- **PubMed update.** `"Disseminated Intravascular Coagulation"[Mesh] AND (guideline*[ti] OR consensus[ti] OR scoring[ti] OR transfusion[tiab] OR cryoprecipitate[tiab])`. For plasma response: `("fresh frozen plasma"[tiab] OR "Plasma Transfusion"[Mesh]) AND (INR[tiab] OR "prothrombin time"[tiab]) AND (random*[tiab] OR bleeding[tiab])`. Add an overlapping Create Date window.
- **Targeted web checks.** `Iba 2025 table 1 overt DIC <50 PT ≥6 D-dimer 7 ULN ISTH clinical score 40216223`; `site:b-s-h.org.uk disseminated intravascular coagulation 50 1 g FFP platelets guideline clinical bleeding`; `Abdel Wahab mild INR 0.07 1.1 1.85 16934060 Muller 81 ICU 54% INR 1.5 trf 12750 original study`. The original Müller abstract furnished the INR figure. Distinguish diagnostic scoring, thresholds for active bleeding and procedural prophylaxis.

## Update triggers

- Reopen ISTH Table 1 when scoring guidance, validation or the local D-dimer assay changes. Check the Surviving Sepsis Campaign when antimicrobial or source-control advice changes.
- Reopen BSH and ISTH treatment guidance when component thresholds or indications change. Recheck local protocols if product choice or dosing changes.
- Recheck plasma-response reports for a correction or a trial showing that a different strategy changes bleeding outcomes in sepsis-associated DIC.

## History

- 2026-12-10 — Created and expanded the original slides on scoring, component choice and INR response.
- 2026-12-12 — Adapted the sepsis case for the web and rechecked the ISTH score, treatment guidance and original laboratory outcome reports. Targeted verification.
