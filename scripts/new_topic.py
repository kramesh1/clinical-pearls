import argparse
import re
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description="Create a draft topic from the lesson and evidence templates.")
    parser.add_argument("slug", help="Lowercase words separated by hyphens")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
        parser.error("use a lowercase slug with hyphens")

    topic = ROOT / "content" / "topics" / args.slug
    try:
        topic.mkdir()
    except FileExistsError:
        parser.error(f"{topic.relative_to(ROOT)} already exists")

    for name in ("lesson.toml", "evidence.md"):
        copyfile(ROOT / "templates" / name, topic / name)
    print(f"Draft created in {topic.relative_to(ROOT)}. Replace the template fields before building.")


if __name__ == "__main__":
    main()
