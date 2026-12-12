# Choosing an ARB by indication

Evidence checked 2026-12-12

## Teaching scope

Four minutes for adult internal medicine learners. Use diabetic nephropathy to teach indication-first prescribing and compare HFrEF and post-MI evidence. The older slide compared eight agents. This case selects the four with direct links to the case and its variations.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `renaal` | [Brenner et al. RENAAL. New England Journal of Medicine, 2001.](https://doi.org/10.1056/NEJMoa011161) | Double-blind randomized losartan 50–100 mg daily versus placebo. Composite event counts 327 versus 359. Risk reduction 16%, P=.02. |
| `idnt` | [Lewis et al. IDNT. New England Journal of Medicine, 2001.](https://doi.org/10.1056/NEJMoa011303) | Target doses were irbesartan 300 mg daily and amlodipine 10 mg daily. Relative reductions versus placebo and amlodipine are time-to-event estimates and independent of achieved blood pressure in the analysis. |
| `charm` | [Granger et al. CHARM-Alternative. Lancet, 2003.](https://pubmed.ncbi.nlm.nih.gov/13678870/) | Symptomatic HF and LVEF ≤40%. Candesartan target 32 mg once daily versus placebo. Cardiovascular death or heart failure admission 33% versus 40%, unadjusted HR 0.77 (95% CI 0.67–0.89). |
| `valiant` | [Pfeffer et al. VALIANT. New England Journal of Medicine, 2003.](https://doi.org/10.1056/NEJMoa032292) | Individual active arms had 4,909 patients each. Death HR 1.00 (97.5% CI 0.90–1.11) versus captopril, with the prespecified noninferiority criterion met. |
| `ada` | [American Diabetes Association. CKD and risk management, Standards of Care 2026.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12690176/) | Recommendations 11.6a and 11.6b. ACE inhibitor or ARB titrated to maximum tolerated dose in diabetes with hypertension and severely increased albuminuria or eGFR <60, with potassium and eGFR monitoring. |
| `hf-guideline` | [2022 AHA/ACC/HFSA Guideline for the Management of Heart Failure.](https://doi.org/10.1016/j.jacc.2021.12.012) | §7.3.1 gives ARB recommendation with ACE inhibitor intolerance due to cough or angioedema and when ARNI is not feasible. |
| `cozaar` | [Cozaar U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9949448f-c3b9-44ee-94ed-c1aca8c90f39) | §§1.3, 2 and 12.3. Losartan parent and active metabolite terminal half-lives. |
| `avapro` | [Avapro U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98) | §§1.2, 2 and 12.3. Labeled diabetic-nephropathy dose is 300 mg daily. |
| `atacand` | [Atacand U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=94a59260-d2b6-464a-b5b9-bbc599e57e10) | §§1.3, 2 and 12.3. HF starting dose is 4 mg once daily. |
| `diovan` | [Diovan U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) | §§1–2 and 12.3. Start 40 mg twice daily for HF or 20 mg twice daily for post-MI therapy, then titrate as tolerated. |

For the broader comparison, revisit [LIFE](https://pubmed.ncbi.nlm.nih.gov/11937178/), [Val-HeFT](https://pubmed.ncbi.nlm.nih.gov/11759645/), [ONTARGET](https://pubmed.ncbi.nlm.nih.gov/18378520/), [TRANSCEND](https://pubmed.ncbi.nlm.nih.gov/18757085/), [ROADMAP](https://doi.org/10.1056/NEJMoa1007994), the [azilsartan blood-pressure trial](https://pubmed.ncbi.nlm.nih.gov/21282560/) and [MOSES](https://pubmed.ncbi.nlm.nih.gov/15879332/). For eprosartan, check the discontinued section of the [FDA Orange Book](https://www.fda.gov/media/71474/download?attachment=) and the [archived U.S. label](https://www.rxabbvie.com/pdf/teveten.pdf).

## Searches and screening

- **Local leads.** Original ARB prescribing/trial comparison and Curbsiders `rg -in 'RENAAL|IDNT|candesartan|CHARM-Alternative|VALIANT' curbsiders_trial_repo/data/processed/{primary_study_teaching_cards,teaching_pearls}.csv`.
- **PubMed seeds.** `11565518[pmid] OR 11565517[pmid] OR 13678870[pmid] OR 14610160[pmid]`.
- **PubMed update.** `(losartan[tiab] OR irbesartan[tiab] OR candesartan[tiab] OR valsartan[tiab]) AND (hypertension[tiab] OR "heart failure"[tiab] OR "myocardial infarction"[tiab] OR nephropath*[tiab] OR "diabetic kidney disease"[tiab]) AND (random*[tiab] OR trial[tiab] OR "Randomized Controlled Trial"[pt])`. Add an overlapping Create Date window.
- **Targeted web checks.** `site:nejm.org effect irbesartan development diabetic nephropathy 20 percent placebo 23 percent amlodipine 1715 011303` and `site:nejm.org effect valsartan captopril acute myocardial infarction 979 958 0.98 2003 valsartan 10.1056/NEJMoa032292`. Reopened the four DailyMed label records and checked the ADA CKD standards and AHA/ACC/HFSA recommendation.

## Update triggers

- Reopen the four U.S. labels for changes to indications, dosing or pharmacokinetics. Check the Orange Book before discussing availability of discontinued agents.
- Check ADA and AHA/ACC/HFSA guidance for changes to albuminuria-directed therapy or when ARBs are preferred or used as alternatives. Recheck original reports for corrections or newer comparative outcomes data.

## History

- 2026-12-02 — Created the original comparison slide.
- 2026-12-12 — Migrated four drugs to a case-led comparison and rechecked drug labels, landmark findings and the relevant current guidelines. Targeted verification of the web content.
