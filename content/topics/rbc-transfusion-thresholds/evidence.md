# Red blood cell transfusion thresholds

Evidence checked 2026-12-12

## Teaching scope

Five minutes for inpatient learners. Start with stable, nonbleeding adult medical inpatients, then contrast surgery, preexisting cardiovascular disease, and acute MI. Use the U.S. guideline for triggers and identify the NICE target and single-unit recommendations by name.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `aabb` | [Carson et al. 2023 AABB International Guidelines. JAMA.](https://doi.org/10.1001/jama.2023.12914) | Recommendation 1 and remarks. A restrictive 7 g/dL trigger is a strong recommendation in most stable adults. The 7.5 and 8 g/dL thresholds are options drawn from relevant trial populations. |
| `nice` | [NICE NG24 Blood transfusion, §§1.5–1.6.](https://www.nice.org.uk/guidance/ng24/chapter/recommendations) | §1.5.2 gives 70–90 g/L after transfusion when using 70 g/L trigger. §§1.6.1–1.6.2 support single units in adults without active bleeding and clinical/lab reassessment. |
| `aabb-mi` | [Pagano et al. AABB acute-MI transfusion guideline. Annals of Internal Medicine, 2025.](https://pubmed.ncbi.nlm.nih.gov/40825204/) | Conditional liberal strategy below 10 g/dL in hospitalized acute MI, with low certainty and attention to adverse effects. |
| `mint` | [Carson et al. MINT. New England Journal of Medicine, 2023.](https://doi.org/10.1056/NEJMoa2307983) | Original RCT, 3,504 randomized. Restrictive arm generally allowed transfusion below 8 g/dL and strongly recommended it below 7 or for angina refractory to drugs. Liberal arm sought hemoglobin ≥10. Primary outcomes 295/1,749 vs 255/1,755. Superiority test P=.07. |

Companion trial comparison for discussion: [TRICC](https://doi.org/10.1056/NEJM199902113400601) studied euvolemic ICU adults, [TRICS III](https://pubmed.ncbi.nlm.nih.gov/29130845/) studied cardiac surgery, and [FOCUS](https://doi.org/10.1056/NEJMoa1012452) studied adults after hip fracture surgery with cardiovascular disease or risk factors. The [corrected REALITY report](https://jamanetwork.com/journals/jama/fullarticle/2776201) and its [2026 correction](https://doi.org/10.1001/jama.2026.10006) concern a different acute-MI endpoint and noninferiority design. Follow the corrected original when teaching that trial.

## Searches and screening

- **Local and Curbsiders leads.** Original threshold notes and `rg -in 'transfusion threshold|myocardial infarction and anemia|restrictive vs liberal' curbsiders_trial_repo/data/processed/{primary_study_teaching_cards,teaching_pearls}.csv`. Curbsiders #424 supplied the MINT lead.
- **PubMed seeds.** `9971864[pmid] OR 29130845[pmid] OR 22168590[pmid] OR 33560322[pmid] OR 37952133[pmid] OR 37824153[pmid] OR 40825204[pmid]`.
- **PubMed update.** `("Erythrocyte Transfusion"[Mesh] OR "red blood cell transfusion"[tiab] OR "red cell transfusion"[tiab]) AND (threshold*[tiab] OR restrictive[tiab] OR liberal[tiab]) AND (randomized controlled trial[pt] OR guideline[pt] OR practice guideline[pt] OR systematic review[pt] OR random*[tiab])`. Add `AND ("Myocardial Infarction"[Mesh] OR "acute coronary syndrome"[tiab])` for acute MI, and an overlapping Create Date window.
- **Targeted web checks.** `AABB acute myocardial infarction 2025 Pagano 40825204 under 10 conditional low certainty original official`, `site:nice.org.uk/guidance/ng24/chapter/recommendations "70 to 90" "single"`, and `site:nejm.org 10.1056/NEJMoa2307983 myocardial infarction anemia 16.9 14.5 Carson`. Use original trials for events and match trigger, target, population and endpoint.

## Update triggers

- Reopen AABB guidance for a change to stable inpatient, cardiac surgery, orthopedic surgery, preexisting cardiovascular disease or acute-MI thresholds.
- Reopen NICE NG24 if its restrictive targets or single-unit advice change. Check [MINT NCT02981407](https://clinicaltrials.gov/study/NCT02981407) and [REALITY NCT02648113](https://clinicaltrials.gov/study/NCT02648113) for corrections or new outcomes. Check [ACC/AHA ACS guidance](https://doi.org/10.1161/CIR.0000000000001309) if a new MI transfusion trial or pooled analysis changes the recommendation.

## History

- 2026-12-04 — Created the bedside and trial comparison slides.
- 2026-12-12 — Migrated the threshold decision and acute-MI variation. Rechecked AABB, NICE, and the MINT primary result. This was a targeted verification.
