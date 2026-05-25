"""Create a new research workbench Markdown entry from existing templates."""

from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

ENTRY_TYPES = {
    "daily": {
        "dir": DOCS / "daily",
        "template": DOCS / "daily" / "template.md",
        "name": lambda title, today: f"{today}.md",
    },
    "error": {
        "dir": DOCS / "errors",
        "template": DOCS / "errors" / "template.md",
        "name": lambda title, today: f"{today}-{slugify(title or 'error')}.md",
    },
    "simulation": {
        "dir": DOCS / "simulations",
        "template": DOCS / "simulations" / "template.md",
        "name": lambda title, today: f"{today}-{slugify(title or 'simulation')}.md",
    },
    "tool": {
        "dir": DOCS / "tools",
        "template": DOCS / "tools" / "template.md",
        "name": lambda title, today: f"{slugify(title or 'tool')}.md",
    },
    "postprocessing": {
        "dir": DOCS / "postprocessing",
        "template": DOCS / "postprocessing" / "template.md",
        "name": lambda title, today: f"{slugify(title or 'postprocessing')}.md",
    },
}


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "entry"


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    for index in range(2, 1000):
        candidate = path.with_name(f"{stem}-{index}{suffix}")
        if not candidate.exists():
            return candidate
    raise RuntimeError(f"Cannot find available file name for {path}")


def create_entry(kind: str, title: str = "") -> Path:
    if kind not in ENTRY_TYPES:
        choices = ", ".join(sorted(ENTRY_TYPES))
        raise SystemExit(f"Unknown entry type: {kind}. Available: {choices}")

    today = date.today().isoformat()
    config = ENTRY_TYPES[kind]
    template = config["template"]
    target_dir = config["dir"]

    if not template.exists():
        raise SystemExit(f"Template not found: {template}")

    target_dir.mkdir(parents=True, exist_ok=True)
    target = unique_path(target_dir / config["name"](title, today))
    content = template.read_text(encoding="utf-8")

    if title:
        content = content.replace("# 工具名称", f"# {title}", 1)
        content = content.replace("# 流程名称", f"# {title}", 1)
        content = content.replace("# 报错标题", f"# {title}", 1)

    target.write_text(content, encoding="utf-8")
    return target


def main() -> int:
    if len(sys.argv) < 2:
        choices = ", ".join(sorted(ENTRY_TYPES))
        print(f"Usage: python scripts/new_entry.py <{choices}> [title]")
        return 1

    kind = sys.argv[1].strip().lower()
    title = " ".join(sys.argv[2:]).strip()
    target = create_entry(kind, title)
    print(target.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
