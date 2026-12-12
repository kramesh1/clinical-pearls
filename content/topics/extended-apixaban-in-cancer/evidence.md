# Extended apixaban in active cancer

Evidence checked 2026-12-12

## Teaching scope

Four minutes for internal medicine learners. Decide the dose when extending apixaban in adults with active cancer and prior proximal DVT or PE who completed at least six months of therapeutic anticoagulation. Compare 2.5 mg and 5 mg twice daily over one year. Keep initial therapy and decisions about stopping anticoagulation outside the trial comparison.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `api-cat` | [Mahé et al., NEJM 2025](https://doi.org/10.1056/NEJMoa2416112) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/40162636/?dopt=Abstract) | Methods and results. Double-blind RCT, n=1,766. Recurrent VTE 18 vs 24, cumulative incidence 2.1% vs 2.8%, adjusted subhazard ratio 0.76 (95% CI 0.41–1.41, noninferiority margin 2.00). Combined clinically relevant bleeding 102 vs 136, 12.1% vs 15.6%, adjusted subhazard ratio 0.75 (95% CI 0.58–0.97). The 3.5 percentage-point estimate comes from subtracting the reported cumulative incidences. |
| `api-cat-design` | [Mahé et al., design paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9113855/) | Table 1 and outcomes section. Exclusions included VTE during therapeutic anticoagulation and a separate indication for therapeutic anticoagulation. The key secondary outcome combined major and clinically relevant nonmajor bleeding. |
| `eliquis` | [Eliquis U.S. prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e9481622-7cc6-418a-acb6-c5450daae9b0) | §2.1 gives 2.5 mg twice daily after at least six months of treatment for recurrence reduction. §7 covers interactions. DailyMed listed an August 17, 2026 update when checked. |
| `ash` | [ASH guideline, Blood Advances 2021](https://doi.org/10.1182/bloodadvances.2020003442) · [ASH guideline hub](https://www.hematology.org/Resources/Clinical-Practice-Guidelines/Venous-Thromboembolism-Guidelines/Cancer) | Recommendations 32–34 cover extended treatment and reassessment. The guideline predates API-CAT. |

## Searches and screening

- **Local leads.** Started from the December 2, 2026 chalk-talk handout and notes. Searched the local Curbsiders teaching-card and pearl CSVs with `rg -in 'API-CAT|extended (reduced-dose )?apixaban'`. The archive supplied no additional leads for those terms.
- **PubMed seeds.** `40162636[pmid] OR 38537780[pmid] OR 34535037[pmid]`.
- **PubMed update query.** `apixaban[tiab] AND (cancer[tiab] OR malignan*[tiab] OR neoplasm*[tiab] OR "Neoplasms"[mh]) AND ("venous thromboembolism"[tiab] OR VTE[tiab] OR thrombosis[tiab] OR "pulmonary embolism"[tiab]) AND (extend*[tiab] OR "secondary prevention"[tiab] OR "reduced dose"[tiab] OR "low dose"[tiab] OR de-escalat*[tiab] OR "API-CAT"[tiab])`. For the next refresh, append an overlapping Create Date window.
- **Other sources.** Searched the web for `apixaban active cancer extended reduced dose 2.5 API-CAT randomized trial EVE new trials PubMed December 2026 cancer associated VTE after 6 months` and `"NEJMoa2416112" "correction" "erratum" API-CAT clinical trial original report`. Reopened the label, ASH guideline and guideline hub, API-CAT paper and design report. Checked the [2026 ACC scientific statement](https://doi.org/10.1016/j.jacc.2026.05.033) for how it discusses the trial.
- **Screening.** Focused on direct randomized comparisons and official post-trial guidance. The smaller [EVE trial](https://pubmed.ncbi.nlm.nih.gov/38537780/) is relevant context and was omitted from the short case. The API-CAT post hoc studies address prognosis or bleeding prediction. The direct PubMed search-results page did not load in this environment. The December 12 check was a targeted verification of sources and searches, with no claim of a complete database screen.

## Update triggers

- [API-CAT registry](https://clinicaltrials.gov/study/NCT03692065), [EVE registry](https://clinicaltrials.gov/study/NCT03080883), and publication records. Reassess if there is a correction, a new randomized comparison, or direct evidence on stopping versus continuing in active cancer.
- ASH guidance and the ACC statement. Reassess if a new recommendation changes eligibility, dose selection, or how long to continue.
- Eliquis U.S. label §§2.1 and 7. Reassess if adult recurrence-reduction dosing or interaction guidance changes.

## History

- 2026-12-02 — Initial chalk talk anchored in API-CAT. Checked EVE for context, U.S. dosing, and official guidance on continuation.
- 2026-12-12 — Adapted to an online case. Rechecked the quoted results, eligibility caveat, dosing, and guideline wording. The teaching decision stayed the same.
