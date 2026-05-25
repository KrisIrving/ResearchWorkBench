"""Lightweight checks for MkDocs nav targets and index reachability."""

from __future__ import annotations

import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MKDOCS = ROOT / "mkdocs.yml"
INDEX_FILES = {
    DOCS / "index.md",
    DOCS / "daily" / "index.md",
    DOCS / "projects" / "index.md",
    DOCS / "tools" / "index.md",
    DOCS / "postprocessing" / "index.md",
    DOCS / "errors" / "index.md",
    DOCS / "simulations" / "index.md",
    DOCS / "summaries" / "index.md",
}


def collect_nav_paths(items) -> set[Path]:
    paths: set[Path] = set()
    if isinstance(items, list):
        for item in items:
            paths.update(collect_nav_paths(item))
    elif isinstance(items, dict):
        for value in items.values():
            paths.update(collect_nav_paths(value))
    elif isinstance(items, str):
        paths.add((DOCS / items).resolve())
    return paths


def collect_markdown_links() -> set[Path]:
    linked: set[Path] = set()
    pattern = re.compile(r"\]\(([^)]+\.md)(?:#[^)]+)?\)")
    for index_file in INDEX_FILES:
        if not index_file.exists():
            continue
        text = index_file.read_text(encoding="utf-8")
        for match in pattern.findall(text):
            target = (index_file.parent / match).resolve()
            linked.add(target)
    return linked


def main() -> int:
    if not MKDOCS.exists():
        print("mkdocs.yml not found")
        return 1

    config = yaml.safe_load(MKDOCS.read_text(encoding="utf-8"))
    nav_paths = collect_nav_paths(config.get("nav", []))
    docs_files = {path.resolve() for path in DOCS.rglob("*.md")}

    missing = sorted(path for path in nav_paths if not path.exists())
    if missing:
        print("Missing nav targets:")
        for path in missing:
            print(f"  - {path.relative_to(ROOT)}")
    else:
        print("Nav targets: OK")

    linked = collect_markdown_links()
    reachable = nav_paths | linked
    maybe_unlinked = sorted(
        path for path in docs_files
        if path not in reachable and path.name != "template.md"
    )

    if maybe_unlinked:
        print("Possibly not linked from nav or module indexes:")
        for path in maybe_unlinked:
            print(f"  - {path.relative_to(ROOT)}")
    else:
        print("Index reachability: OK")

    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
