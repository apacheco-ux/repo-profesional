#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from dataclasses import dataclass

REPO_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = ["README.md", ".gitignore"]
REQUIRED_DIRS = ["scripts", "docs", "src", "tests"]

FORBIDDEN_DIRS = [".venv", "__pycache__", ".pytest_cache"]
FORBIDDEN_FILES = [".env"]  # (opcional) si quieres prohibir subirlo


@dataclass
class CheckResult:
    ok: bool
    messages: list[str]


def check_required_files(root: Path) -> CheckResult:
    missing = [f for f in REQUIRED_FILES if not (root / f).exists()]
    if missing:
        return CheckResult(False, [f"Falta archivo requerido: {m}" for m in missing])
    return CheckResult(True, ["OK: archivos requeridos presentes"])


def check_required_dirs(root: Path) -> CheckResult:
    missing = [d for d in REQUIRED_DIRS if not (root / d).exists()]
    if missing:
        return CheckResult(False, [f"Falta carpeta requerida: {m}" for m in missing])
    return CheckResult(True, ["OK: carpetas requeridas presentes"])


def check_forbidden(root: Path) -> CheckResult:
    msgs: list[str] = []
    ok = True

    for d in FORBIDDEN_DIRS:
        if (root / d).exists():
            ok = False
            msgs.append(f"Carpeta prohibida dentro del repo: {d} (debería ir en .gitignore o fuera)")

    for f in FORBIDDEN_FILES:
        if (root / f).exists():
            ok = False
            msgs.append(f"Archivo sensible detectado: {f} (no debería subirse)")

    if ok:
        msgs.append("OK: no se detectaron carpetas/archivos prohibidos")
    return CheckResult(ok, msgs)


def main() -> None:
    checks = [
        check_required_files(REPO_ROOT),
        check_required_dirs(REPO_ROOT),
        check_forbidden(REPO_ROOT),
    ]

    all_ok = True
    print("\n🧼 Repo Hygiene Check\n" + "-" * 30)
    for res in checks:
        all_ok = all_ok and res.ok
        for m in res.messages:
            print(("✅ " if res.ok else "❌ ") + m)

    print("-" * 30)
    if all_ok:
        print("✅ Estado: OK (listo para trabajar/compartir)\n")
    else:
        print("❌ Estado: FALLOS (corrige antes de compartir)\n")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
