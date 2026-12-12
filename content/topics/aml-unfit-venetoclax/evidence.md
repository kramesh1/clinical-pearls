# How long to give venetoclax in cycle 1 of AML

Evidence checked 2026-12-12

## Teaching scope

Five minutes for medicine or hematology learners. Focus on newly diagnosed non-APL AML in adults ineligible for conventional induction. The case addresses duration on an azacitidine backbone, and separates suspected antecedent CMML, overt CMML without transformation and AML.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `viale` | [DiNardo et al. VIALE-A. New England Journal of Medicine, 2020.](https://doi.org/10.1056/NEJMoa2012971) | Phase 3 RCT, 431 in the intention-to-treat population. Overall survival HR 0.66 (95% CI 0.52–0.85). CR/CRi 66.4% vs 28.3%. The schedule planned venetoclax through day 28 per 28-day cycle, with protocol-defined modifications. |
| `opti` | [Borate et al. OPTI-AML. Blood, 2026.](https://doi.org/10.1182/blood.2026034611) | Randomized phase 2 comparing 14 versus 28 days in cycles 1–2. CR 43.0% versus 49.4%. Difference and CI are in the opposite arm order. Noninferiority was not established. Genotype subgroup data are exploratory. |
| `ash` | [ASH guidelines for newly diagnosed AML in older adults, 2026.](https://doi.org/10.1182/bloodadvances.2025017934) | Recommendation 4c conditionally favors HMA–venetoclax over HMA alone when conventional induction and postremission treatment are unsuitable. Check mutation-specific guidance, including recommendation 5b for IDH1. |
| `venclexta` | [Venclexta U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) | §§2.3–2.6, 5 and 14.2. Review ramp-up, tumor lysis, interaction dose adjustments, infection, and Table 6 rules for postremission cytopenias. |
| `who` | [Khoury et al. WHO 5th edition, myeloid and histiocytic/dendritic neoplasms, 2022.](https://www.nature.com/articles/s41375-022-01613-1) | CMML criteria and blast equivalents. Interpret prior sustained monocytosis with morphology, clonality and the applicable classification. |
| `onida` | [Onida et al. HMA plus venetoclax in CMML-derived AML. European Journal of Haematology, 2026.](https://doi.org/10.1111/ejh.70356) | Retrospective cohort of 23 patients. CR/iCR 39.2%, median overall survival 11.2 months from AML transformation. No comparison of venetoclax durations. |

For historical and supplemental discussion, see [AML14](https://pubmed.ncbi.nlm.nih.gov/17315155/), [DACO-016](https://pubmed.ncbi.nlm.nih.gov/22689805/), [AZA-AML-001](https://pmc.ncbi.nlm.nih.gov/articles/PMC4504945/), [VIALE-C](https://pubmed.ncbi.nlm.nih.gov/32219442/) and [final VIALE-A follow-up](https://pubmed.ncbi.nlm.nih.gov/38343151/). For CMML without transformation, [DACOTA](https://pubmed.ncbi.nlm.nih.gov/36455187/) compared decitabine and hydroxyurea. [Bazinet](https://pubmed.ncbi.nlm.nih.gov/36063832/) and [Bataller](https://pubmed.ncbi.nlm.nih.gov/38316133/) studied HMA–venetoclax in mixed MDS/CMML early-phase cohorts. Those are distinct from randomized AML schedule data. The [FDA oral decitabine–cedazuridine plus venetoclax approval](https://www.fda.gov/drugs/cancer-approvals/fda-approves-oral-combination-decitabine-and-cedazuridine-tablets-venetoclax-newly-diagnosed-acute) addresses a separate backbone.

## Searches and screening

- **Local leads.** Original AML chalk talk and Curbsiders `rg -in 'venetoclax|myelomonocytic|acute myeloid leukemia|VIALE-A|azacitidine' curbsiders_trial_repo/data/processed/{primary_study_teaching_cards,teaching_pearls}.csv`.
- **PubMed seeds.** `32786187[pmid] OR 38343151[pmid] OR 42520193[pmid] OR 43103831[pmid]`.
- **PubMed update.** `venetoclax[tiab] AND (AML[tiab] OR "acute myeloid leukemia"[tiab]) AND (duration[tiab] OR schedule[tiab] OR OPTI-AML[tiab] OR cytopenia[tiab])`. Separate CMML search: `(CMML[tiab] OR "chronic myelomonocytic leukemia"[tiab]) AND (venetoclax[tiab] OR DACOTA[tiab])`. Add an overlapping Create Date window.
- **Targeted web checks.** `site:pubmed.ncbi.nlm.nih.gov 42520193 OPTI AML 43.0 49.4 Borate 14 28 venetoclax noninferiority 2026`, `site:nejm.org VIALE A DiNardo azacitidine venetoclax 14.7 9.6 431 2020 NEJMoa2012971`, and `Onida venetoclax after chronic myelomonocytic leukemia blast transformation 43103831 2026 hypomethylating 23 patient`. Check label and updated ASH guidance separately. Screen by treatment backbone, cycles compared, primary endpoint, noninferiority margin and classification.

## Update triggers

- Reopen [VIALE-A](https://clinicaltrials.gov/study/NCT02993523), [OPTI-AML](https://clinicaltrials.gov/study/NCT03013998) and their publications for corrections, survival follow-up or new randomized schedule comparisons.
- Recheck the FDA-approved prescribing information for venetoclax, especially indication, partner drug, schedule, azole interaction and cytopenia changes.
- Reopen [ASH AML guidelines](https://www.hematology.org/Resources/Clinical-Practice-Guidelines/Acute-Myeloid-Leukemia-Guidelines) and the cohort literature when mutation-specific or antecedent-disease evidence changes the guidance.

## History

- 2026-12-03 — Created the original six-slide chalk talk, including the trial and FDA timeline.
- 2026-12-12 — Adapted the cycle-1 duration decision and the postremission counterexample. Rechecked OPTI-AML, VIALE-A, ASH guidance, label and the CMML-derived AML study. Targeted verification.
