---
name: clinical-pearl
description: Draft, migrate, or refresh a Clinical Pearls case for teaching on rounds. Use when a request changes a clinical lesson, its citations, or its evidence search record.
---

# Author a clinical pearl

1. Define one clinical decision, the intended learners, a fictional vignette, and what learners should be able to do in 3–5 minutes. Ask the decision before showing the answer. Add one variation that changes the decision when it helps.
2. Use any supplied notes, prior chalk talks, and the Curbsiders archive as leads. If the legacy workspace is available, search its `curbsiders_trial_repo/data/processed/primary_study_teaching_cards.csv` and `teaching_pearls.csv` by topic, drug, trial, or PMID. Search beyond the archive. Record search terms and scope even when a lead is unhelpful.
3. Verify trial claims in original reports and consult protocols, supplements, or corrections for eligibility and endpoints. Check current official guidance for recommendations and current U.S. prescribing information for indications, doses, and warnings. For trial comparisons, preserve the population, comparator, follow-up, endpoint definitions, absolute rates and meaningful uncertainty. State what a noninferiority, superiority, or exploratory design supports. Mark relevant off-label or local practice explicitly. Flag material evidence gaps for review.
4. For new content run `python3 scripts/new_topic.py <slug>`. Follow the [lesson](../../../templates/lesson.toml) and [evidence record](../../../templates/evidence.md) templates. Use `[@source-id]` beside each clinical claim and in table captions or rows as appropriate. The page renders named links to the actual sources as well as a source list. Include a source-to-claim map, exact rerunnable searches, screening scope, and source-specific update triggers in `evidence.md`.
5. On refresh, use the saved searches and overlap the previous PubMed Create Date window. Reopen original sources, corrections, guidance, and labels independently. Update the lesson and dated record together, including what changed or why the takeaway still holds. If a source cannot be verified, record the gap and keep the previous evidence date until the review is complete.
6. Validate and preview the lesson. Check the case, answer, evidence comparison, and next-step wording. In the proposed change, summarize the takeaway, evidence that changed it, and any review question the maintainer needs to resolve. Follow the repository's review and publication instructions.
