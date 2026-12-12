"""Validate Clinical Pearls content and build the GitHub Pages site."""

import argparse
import re
import tomllib
from datetime import date
from html import escape
from pathlib import Path
from shutil import copyfile, rmtree
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "content" / "topics"
OUTPUT = ROOT / "_site"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CITATION = re.compile(r"\[@([a-z0-9]+(?:-[a-z0-9]+)*)\]")
RECORD_SECTIONS = (
    "Teaching scope", "Source-to-claim map", "Searches and screening", "Update triggers", "History",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def field(data, name):
    value = data.get(name)
    require(isinstance(value, str) and value.strip(), f"{name} must be nonempty text")
    return value


def citation_ids(value):
    require("[@" not in CITATION.sub("", value), "malformed citation. Use [@source-id]")
    return set(CITATION.findall(value))


def checked_claim(value, used, context):
    ids = citation_ids(value)
    require(ids, f"{context} must include a citation")
    used.update(ids)


def load_topic(folder):
    require(SLUG.fullmatch(folder.name), "topic folder must be a lowercase hyphenated slug")
    raw = (folder / "lesson.toml").read_text(encoding="utf-8")
    record = (folder / "evidence.md").read_text(encoding="utf-8")
    require(not re.search(r"\bTODO\b", raw + record), "replace the template placeholders")
    lesson = tomllib.loads(raw)
    for name in ("title", "specialty", "goal", "case", "question", "answer", "application"):
        field(lesson, name)
    require(lesson.get("status") in ("draft", "published"), "status must be draft or published")
    require(type(lesson.get("minutes")) is int and 3 <= lesson["minutes"] <= 5, "minutes must be 3–5")
    tags = lesson.get("tags", [])
    require(isinstance(tags, list) and all(isinstance(t, str) and t.strip() for t in tags),
            "tags must be a list of nonempty strings")
    checked = lesson.get("evidence_checked")
    require(type(checked) is date and checked > date(2000, 1, 1),
            "evidence_checked must be a TOML date (YYYY-MM-DD)")
    lines = record.splitlines()
    require(f"Evidence checked {checked}" in lines, "evidence.md must match evidence_checked")
    for section in RECORD_SECTIONS:
        require(f"## {section}" in lines, f"evidence.md is missing the {section} heading")
    require(any(line.startswith(f"- {checked} — ") for line in lines),
            "evidence.md needs a history entry for evidence_checked")

    sources = {}
    source_list = lesson.get("sources")
    require(isinstance(source_list, list) and source_list, "add at least one [[sources]] entry")
    for source in source_list:
        require(isinstance(source, dict), "each source must be a table")
        key = field(source, "id")
        require(SLUG.fullmatch(key) and key not in sources, f"invalid or duplicate source id {key}")
        field(source, "short")
        field(source, "label")
        url = urlsplit(field(source, "url"))
        require(url.scheme == "https" and url.hostname and not url.username,
                f"source {key} needs a public HTTPS URL")
        sources[key] = source

    used = set()
    checked_claim(lesson["answer"], used, "answer")
    checked_claim(lesson["application"], used, "application")
    if "variation_question" in lesson or "variation_answer" in lesson:
        field(lesson, "variation_question")
        checked_claim(field(lesson, "variation_answer"), used, "variation_answer")

    evidence = lesson.get("evidence")
    require(isinstance(evidence, list) and evidence, "add at least one [[evidence]] entry")
    for section in evidence:
        require(isinstance(section, dict), "each evidence entry must be a table")
        field(section, "heading")
        checked_claim(field(section, "body"), used, section["heading"])
        if "table" in section:
            table = section["table"]
            require(isinstance(table, dict), "evidence table must be a TOML table")
            checked_claim(field(table, "caption"), used, "table caption")
            columns = table.get("columns")
            require(isinstance(columns, list) and len(columns) >= 2, "table needs at least two columns")
            rows = table.get("rows")
            require(isinstance(rows, list) and rows, "table needs at least one data row")
            for row in [columns, *rows]:
                require(isinstance(row, list) and len(row) == len(columns), "table row has the wrong width")
                for cell in row:
                    require(isinstance(cell, str) and cell.strip(), "table cells must be nonempty strings")
                    used.update(citation_ids(cell))

    require(not used - sources.keys(), f"undefined citations: {', '.join(sorted(used - sources.keys()))}")
    require(not sources.keys() - used, f"unused sources: {', '.join(sorted(sources.keys() - used))}")
    return lesson | {"slug": folder.name, "sources": sources}


def cited(value, sources):
    parts = []
    last = 0
    for match in CITATION.finditer(value):
        parts.append(escape(value[last:match.start()]))
        source = sources[match.group(1)]
        parts.append(f'<a class="citation" href="{escape(source["url"])}">{escape(source["short"])}</a>')
        last = match.end()
    parts.append(escape(value[last:]))
    return "".join(parts)


def date_label(value):
    return f"{value:%b} {value.day}, {value.year}"


def layout(title, body, relative="", scripts=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="{relative}style.css">
  {scripts}
</head>
<body>
  <a href="#main" class="skip">Skip to content</a>
  <header class="masthead">
    <div class="shell header-inner">
      <a class="wordmark" href="{relative}index.html"><span class="brand-mark" aria-hidden="true">✦</span> Clinical Pearls</a>
      <nav aria-label="Main"><a href="{relative}index.html#library">Case library</a></nav>
    </div>
  </header>
  {body}
  <footer class="shell footer">Clinical Pearls · Teaching cases for clinicians</footer>
</body>
</html>
"""


def library(lessons):
    cards = []
    for lesson in lessons:
        title = escape(lesson["title"])
        question = escape(lesson["question"])
        search = escape(" ".join(lesson.get("tags", [])))
        draft = " · Draft preview" if lesson["status"] == "draft" else ""
        cards.append(f"""
      <article class="case-card" data-terms="{search}">
        <div class="card-meta">{escape(lesson["specialty"])} · {lesson["minutes"]} min{draft}</div>
        <h3><a href="pearls/{lesson["slug"]}/index.html">{title}<span class="arrow" aria-hidden="true">↗</span></a></h3>
        <p>{question}</p>
        <div class="card-date">Evidence checked <time datetime="{lesson["evidence_checked"]}">{date_label(lesson["evidence_checked"])}</time></div>
      </article>""")
    empty = "" if cards else "<p>No cases have been published yet.</p>"
    body = f"""
  <main id="main" class="shell">
    <section class="hero">
      <h1>One case. One clinical decision.</h1>
      <p>Case-based teaching for rounds, with evidence you can open at the bedside.</p>
    </section>
    <section id="library" class="library" aria-labelledby="library-title">
      <div class="library-head">
        <h2 id="library-title">Case library</h2>
        <div id="search-wrap" class="search" hidden>
          <label for="search">Search cases</label>
          <input id="search" type="search" placeholder="Topic, specialty, or keyword">
        </div>
      </div>
      <div class="card-grid">{"".join(cards)}</div>
      {empty}
      <p id="search-empty" role="status"></p>
    </section>
  </main>"""
    return layout("Clinical Pearls", body, scripts='<script src="search.js" defer></script>')


def comparison(table, sources):
    headings = "".join(f'<th scope="col">{cited(c, sources)}</th>' for c in table["columns"])
    rows = []
    for label, *values in table["rows"]:
        cells = "".join(f"<td>{cited(value, sources)}</td>" for value in values)
        rows.append(f'<tr><th scope="row">{cited(label, sources)}</th>{cells}</tr>')
    return f"""
      <div class="table-wrap" tabindex="0" role="region" aria-label="Evidence comparison">
        <table>
          <caption>{cited(table["caption"], sources)}</caption>
          <thead><tr>{headings}</tr></thead>
          <tbody>{"".join(rows)}</tbody>
        </table>
      </div>"""


def case_page(lesson):
    sources = lesson["sources"]
    evidence = []
    for section in lesson["evidence"]:
        table = comparison(section["table"], sources) if "table" in section else ""
        evidence.append(f"""
        <section class="evidence-block">
          <h3>{escape(section["heading"])}</h3>
          <p>{cited(section["body"], sources)}</p>{table}
        </section>""")
    variation = ""
    if "variation_question" in lesson:
        variation = f"""
      <details class="variation">
        <summary>{escape(lesson["variation_question"])}</summary>
        <p>{cited(lesson["variation_answer"], sources)}</p>
      </details>"""
    source_list = "".join(
        f'<li><a href="{escape(source["url"])}">{escape(source["label"])}</a></li>'
        for source in sources.values()
    )
    draft = " · Draft preview" if lesson["status"] == "draft" else ""
    body = f"""
  <main id="main" class="shell lesson">
    <a class="back" href="../../index.html#library">← Case library</a>
    <article>
      <header class="lesson-header">
        <div class="card-meta">{escape(lesson["specialty"])} · {lesson["minutes"]} min{draft}</div>
        <h1>{escape(lesson["title"])}</h1>
        <p class="lesson-goal">{escape(lesson["goal"])}</p>
      </header>
      <section class="vignette" aria-labelledby="case-title">
        <h2 id="case-title">The case</h2>
        <p>{escape(lesson["case"])}</p>
        <p class="question">{escape(lesson["question"])}</p>
      </section>
      <details class="answer">
        <summary>Reveal the answer</summary>
        <div class="answer-body">
          <p class="pearl">{cited(lesson["answer"], sources)}</p>
          <h2>The evidence</h2>
          {"".join(evidence)}
          <h2>Apply it</h2>
          <p>{cited(lesson["application"], sources)}</p>
          {variation}
        </div>
      </details>
      <section class="source-list" aria-labelledby="sources-title">
        <h2 id="sources-title">Sources</h2>
        <ul>{source_list}</ul>
        <p class="card-date">Evidence checked <time datetime="{lesson["evidence_checked"]}">{date_label(lesson["evidence_checked"])}</time></p>
      </section>
    </article>
  </main>"""
    return layout(f'{lesson["title"]} · Clinical Pearls', body, relative="../../")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate all topics without writing the site")
    parser.add_argument("--include-drafts", action="store_true", help="Include drafts in a local preview")
    args = parser.parse_args()

    lessons, errors = [], []
    for folder in sorted(TOPICS.iterdir()):
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        try:
            lessons.append(load_topic(folder))
        except (OSError, ValueError) as error:
            errors.append(f"{folder.name}: {error}")
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    if args.check:
        print(f"Validated {len(lessons)} topic(s).")
        return

    visible = [lesson for lesson in lessons if args.include_drafts or lesson["status"] == "published"]
    visible.sort(key=lambda lesson: (lesson["specialty"].casefold(), lesson["title"].casefold()))
    if OUTPUT.exists():
        rmtree(OUTPUT)
    OUTPUT.mkdir()
    for asset in ("style.css", "search.js"):
        copyfile(ROOT / "site" / asset, OUTPUT / asset)
    (OUTPUT / "index.html").write_text(library(visible), encoding="utf-8")
    (OUTPUT / ".nojekyll").touch()
    for lesson in visible:
        page = OUTPUT / "pearls" / lesson["slug"]
        page.mkdir(parents=True)
        (page / "index.html").write_text(case_page(lesson), encoding="utf-8")
    print(f"Built {len(visible)} case(s) in {OUTPUT.relative_to(ROOT)}.")


if __name__ == "__main__":
    main()
