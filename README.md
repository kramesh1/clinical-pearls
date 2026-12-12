# Clinical Pearls

A teaching library for rounds. Each case poses one clinical decision, gives learners a moment to answer, then reveals a short teaching point, the evidence behind it, and how to apply it. [Open the case library](https://kramesh1.github.io/clinical-pearls/).

## Preview

Use Python 3.11 or newer. Check with `python3 --version` and use a versioned Python command if your system default is older. The build uses the standard library.

```sh
python3 scripts/build.py --include-drafts
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [the local case library](http://127.0.0.1:8000/). The pilot is [extended apixaban in active cancer](content/topics/extended-apixaban-in-cancer/evidence.md).

## Make or refresh a case

1. Give an agent a [case request](.github/ISSUE_TEMPLATE/clinical-pearl.yml) or ask in chat. For example, “Use `$clinical-pearl` to teach a four-minute decision about twice- versus three-times-daily UFH for VTE prophylaxis in adult medical inpatients. Start from our queued chalk talk and verify how the original studies defined VTE and bleeding.”
2. The agent follows [AGENTS.md](AGENTS.md) and the [clinical-pearl skill](.agents/skills/clinical-pearl/SKILL.md). It drafts a lesson, verifies claims, records exact searches and update triggers, and opens or proposes a reviewable change. The topic folder contains the editable `lesson.toml` and `evidence.md`.
3. Review the public wording and applicability, then set `status = "published"` for a case you want on the site. Merging into `main` builds the library and deploys the public pages once GitHub Pages is enabled.

For an update, ask “Refresh the [topic] pearl with its saved searches and show me what changed.” The same URL and the audit trail stay with the topic.

Run `python3 scripts/build.py --check` to validate all topics. The checks cover fields, citations, tables, and matching evidence-record dates. They do not verify clinical claims. Both builds recreate the generated `_site/` directory. The regular build includes only published cases.

## Set up GitHub Pages

This repository uses **GitHub Actions** under **Settings → Pages → Build and deployment**. When setting up a copy, select that source and run **Clinical Pearls** from the Actions tab for its first deployment. Pull requests validate and build the lesson pages. Merges to `main` deploy eligible pages. [GitHub Pages setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

The workflow uploads only generated files. Repository visibility governs who can read the source files, including drafts and evidence records. The site uses relative URLs, so it works under the GitHub project path `/clinical-pearls/`.
