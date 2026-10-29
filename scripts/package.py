"""Build packages/<slug>.skill for every skill in catalog.json.

A .skill file is a zip of the skill folder, rooted at the folder name, the
format the Claude app imports with "Save skill". Standard library only.
"""
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONTMATTER = re.compile(r"\A---\nname: ([a-z0-9-]+)\ndescription: .+?\n---\n", re.S)


def package(slug: str) -> Path:
    source = ROOT / "skills" / slug
    skill_md = (source / "SKILL.md").read_text(encoding="utf-8")
    match = FRONTMATTER.match(skill_md)
    if not match or match.group(1) != slug:
        raise ValueError(f"{slug}: SKILL.md frontmatter must start with name: {slug} and a description")
    target = ROOT / "packages" / f"{slug}.skill"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file() and not path.name.startswith("."):
                archive.write(path, Path(slug) / path.relative_to(source))
    return target


def main() -> None:
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    slugs = [entry["slug"] for entry in catalog]
    folders = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
    if sorted(slugs) != folders:
        raise ValueError(f"catalog.json {sorted(slugs)} does not match skills/ {folders}")
    for slug in slugs:
        print(package(slug).relative_to(ROOT))


if __name__ == "__main__":
    main()
