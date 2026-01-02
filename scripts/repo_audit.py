#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = REPO_ROOT / "docs"
REPORT_PATH = DOCS_DIR / "repo_audit_report.md"

CHECKLIST = [
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "Makefile o task runner",
    "pre-commit (format + lint)",
    "CI básico (GitHub Actions)",
]

def main() -> None:
    DOCS_DIR.mkdir(exist_ok=True)

    lines: list[str] = []
    lines.append("# 📊 Repo Audit Report\n")
    lines.append(f"Fecha: {datetime.now().isoformat()}\n")
    lines.append("## 📁 Estructura del repositorio\n")

    for path in sorted(REPO_ROOT.iterdir()):
        if path.name.startswith("."):
            continue
        lines.append(f"- {path.name}/" if path.is_dir() else f"- {path.name}")

    lines.append("\n## ✅ Checklist de mejoras\n")
    for item in CHECKLIST:
        lines.append(f"- [ ] {item}")

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print(f"✅ Reporte generado: {REPORT_PATH}")

if __name__ == "__main__":
    main()
