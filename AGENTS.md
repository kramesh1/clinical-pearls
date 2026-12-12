# Clinical Pearls

Clinical Pearls is a small web library for teaching clinical decisions on rounds. For a new lesson, a migration, or an evidence refresh, follow [the clinical-pearl skill](.agents/skills/clinical-pearl/SKILL.md).

- Keep the teaching page and its dated evidence record together in `content/topics/<slug>/`. Keep published slugs stable. The build generates the library index.
- Start from the templates in `templates/`. Preview with `python3 scripts/build.py --include-drafts`. Run `python3 scripts/build.py --check` before proposing a change.
- Use fictional vignettes. Keep patient information, private notes, licensed source files, and raw archives outside this repository, including draft branches and issues.
- Keep new cases in draft until the maintainer signs off on the clinical wording and applicability. Submit changes to existing cases for review before merging. CI checks structure and builds pages. The reviewer checks the clinical interpretation.
