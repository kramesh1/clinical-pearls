# Choosing a beta blocker for stable HFrEF

Evidence checked 2026-12-12

## Teaching scope

Four minutes for inpatient learners. Teach an oral choice in stable HFrEF, then contrast its purpose and time scale with short-term IV rate control. The original three-slide binding and half-life charts cover additional agents and remain with the local chalk-talk library.

## Source-to-claim map

| Claim or citation ID | Original source | Section, result, limitation |
| --- | --- | --- |
| `hf` | [2022 AHA/ACC/HFSA Guideline for the Management of Heart Failure.](https://doi.org/10.1016/j.jacc.2021.12.012) | §7.3.2 and Table 14. The three options for symptomatic HFrEF and their evidence-based use. |
| `cibis` | [CIBIS-II investigators. Lancet, 1999.](https://pubmed.ncbi.nlm.nih.gov/10023943/) | 2,647 symptomatic NYHA class III–IV patients with LVEF ≤35%. Mortality 11.8% vs 17.3%, HR 0.66 (95% CI 0.54–0.81). |
| `merit` | [MERIT-HF investigators. Lancet, 1999.](https://pubmed.ncbi.nlm.nih.gov/10376614/) | 3,991 stable NYHA class II–IV adults with LVEF ≤40%. Relative risk of death 0.66 (95% CI 0.53–0.81). Annualized rates 7.2% and 11.0%. |
| `copernicus` | [Packer et al. COPERNICUS. New England Journal of Medicine, 2001.](https://doi.org/10.1056/NEJM200105313442201) | 2,289 clinically euvolemic adults with severe HF and EF <25%. Estimated mortality risk reduction 35% (95% CI 19–48%). |
| `baker` | [Baker. Human β-adrenoceptor subtype binding. British Journal of Pharmacology, 2005.](https://doi.org/10.1038/sj.bjp.0706048) | Table 2, cloned human receptors in CHO cells. Ratios use Kd(β₂)/Kd(β₁), with a value above 1 favoring β₁. Binding preference varies by assay and cannot quantify clinical airway risk. |
| `toprol` | [Toprol-XL U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=991fe00b-498b-400e-9e5b-921cb07d9b2c) | §§2, 5 and 12. Once-daily formulation, bronchospastic-disease warning, and relative β₁ selectivity. Plasma half-life about 3–7 hours. |
| `coreg` | [Coreg U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39) | §§5 and 12. Nonselective adrenergic activity, bronchospasm precautions, and additional α₁ blockade. |
| `albuterol` | [Ventolin HFA U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6dc143e7-6bab-42c8-b3e9-9d604d202e73) | §§7.1 and 12.1. β₂ stimulation relaxes bronchial smooth muscle. β blockade can oppose the effect of a β₂ agonist. |
| `esmolol` | [Esmolol injection U.S. prescribing information.](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=59ba978b-a393-421c-9a67-77e690249d88) | §§1 and 12.1–12.3. Short-term rate-control indication and elimination half-life of about nine minutes. |
| `landiolol` | [Rapiblyk U.S. prescribing information.](https://www.dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=27e7f20f-78a4-f1a9-e063-6394a90ae465&type=display) | §§1 and 12.1–12.3. β₁ blocker with approximately four-minute elimination half-life, including a 4.5-minute steady-state estimate in §12.3. |

For metoprolol tartrate pharmacokinetics see [Lopressor U.S. label §12.3](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b5f4fed2-369c-4808-a682-8a5b8cfdbb4f). For cross-experiment limitations see [Baker 2010](https://doi.org/10.1111/j.1476-5381.2010.00754.x) and [Baker et al. 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371235/).

## Searches and screening

- **Local leads.** Original slide notes and Curbsiders `rg -in 'carvedilol|metoprolol|bisoprolol|beta.blocker|HFrEF' curbsiders_trial_repo/data/processed/{primary_study_teaching_cards,teaching_pearls}.csv`.
- **PubMed seeds.** `10023943[pmid] OR 10376614[pmid] OR 11386263[pmid]`.
- **PubMed update.** `(bisoprolol[tiab] OR carvedilol[tiab] OR metoprolol[tiab]) AND (HFrEF[tiab] OR "heart failure"[tiab]) AND (random*[tiab] OR guideline*[tiab])`. For the IV variation run `(landiolol[tiab] OR esmolol[tiab]) AND ("atrial fibrillation"[tiab] OR "rate control"[tiab] OR pharmacokinetic*[tiab])`. Add an overlapping Create Date window.
- **Targeted web checks.** `2022 AHA ACC HFSA 7.3.2 bisoprolol carvedilol sustained release metoprolol succinate HFrEF guideline COPERNICUS CIBIS II MERIT HF`; `site:dailymed.nlm.nih.gov Rapiblyk 4.5 minutes esmolol 9 minutes half life landiolol`; `Baker 2005 0706048 metoprolol bisoprolol carvedilol beta 1 selectivity original receptor binding human 2.3 13.5 4.5`. Screen clinical outcomes separately from receptor binding and label pharmacokinetics.

## Update triggers

- Reopen the HF guideline if its three recommended agents, timing of initiation or formulation advice changes.
- Check DailyMed for metoprolol ER, carvedilol, esmolol and landiolol changes to indications, contraindications or pharmacokinetics. Revisit direct studies if newer data clarify safety in COPD or provide comparative HFrEF outcomes.

## History

- 2026-12-07 — Created the oral, IV and receptor physiology slides.
- 2026-12-12 — Migrated the oral decision and IV variation. Rechecked the guideline, original placebo-controlled HF trials, assay and U.S. labels used in the web case. Targeted verification.
