#!/usr/bin/env python3
"""Valida la coherencia entre núcleos, adaptadores y plantillas de uso.

Uso:
    python scripts/validate.py [--root RUTA_AL_REPO]

Comprobaciones:
  - existen las siete Skills esperadas, en skills/ y en adapters/opencode/;
  - el núcleo no tiene frontmatter de herramienta;
  - el adaptador tiene frontmatter válido con name, description y
    disable-model-invocation: true;
  - el adaptador delega en la ruta canónica del núcleo y conserva el
    placeholder canonical_repo_path para el instalador;
  - existe un prompt de ejemplo por Skill que apunta a su núcleo y un
    templates/models.md que menciona las siete Skills.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

EXPECTED_SKILLS = (
    "project-init",
    "backlog",
    "story",
    "pair",
    "brain",
    "review",
    "release",
)

CONFIG_PLACEHOLDER = (
    "canonical_repo_path: <ruta al repositorio ai-engineering-methodology>"
)
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


def validate(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    passed: list[str] = []

    cores_dir = root / "skills"
    adapters_dir = root / "adapters" / "opencode"
    for directory in (cores_dir, adapters_dir):
        if not directory.is_dir():
            errors.append(f"Falta el directorio {directory.relative_to(root)}")

    for skill in EXPECTED_SKILLS:
        core = cores_dir / skill / "SKILL.md"
        adapter = adapters_dir / skill / "SKILL.md"
        prompt = root / "templates" / "prompts" / f"{skill}.md"
        problems: list[str] = []

        if not prompt.is_file():
            problems.append(f"falta {prompt.relative_to(root)}")
        elif f"skills/{skill}/SKILL.md" not in prompt.read_text(encoding="utf-8"):
            problems.append(f"el prompt no apunta a skills/{skill}/SKILL.md")

        if not core.is_file():
            problems.append(f"falta {core.relative_to(root)}")
        else:
            core_text = core.read_text(encoding="utf-8")
            if core_text.startswith("---"):
                problems.append("el núcleo contiene frontmatter de herramienta")

        if not adapter.is_file():
            problems.append(f"falta {adapter.relative_to(root)}")
        else:
            adapter_text = adapter.read_text(encoding="utf-8")
            match = FRONTMATTER_RE.match(adapter_text)
            if not match:
                problems.append("el adaptador no tiene frontmatter válido")
            else:
                frontmatter = dict(
                    line.split(":", 1)
                    for line in match.group(1).splitlines()
                    if ":" in line
                )
                name = frontmatter.get("name", "").strip()
                description = frontmatter.get("description", "").strip()
                autoinvoke = frontmatter.get("disable-model-invocation", "").strip()
                if name != skill:
                    problems.append(f"frontmatter name={name!r}, esperado {skill!r}")
                if not description:
                    problems.append("frontmatter sin description")
                if autoinvoke != "true":
                    problems.append("disable-model-invocation debe ser true")

            body = adapter_text[match.end() :] if match else adapter_text
            if body.count(CONFIG_PLACEHOLDER) != 1:
                problems.append("canonical_repo_path debe aparecer una vez en el adaptador")
            delegation = f"<canonical_repo_path>/skills/{skill}/SKILL.md"
            if delegation not in body:
                problems.append(f"falta la delegación a {delegation}")

        if problems:
            errors.append(f"{skill}: " + "; ".join(problems))
        else:
            passed.append(skill)

    models = root / "templates" / "models.md"
    if not models.is_file():
        errors.append("falta templates/models.md")
    else:
        models_text = models.read_text(encoding="utf-8").lower()
        for skill in EXPECTED_SKILLS:
            if skill.lower() not in models_text:
                errors.append(f"templates/models.md no menciona {skill}")

    REMAINING_TEMPLATES = (
        "ADR.md",
        "story-plan.md",
        "review-report.md",
        "session-handoff.md",
    )
    for template_name in REMAINING_TEMPLATES:
        template_file = root / "templates" / template_name
        if not template_file.is_file():
            errors.append(f"falta plantilla {template_file.relative_to(root)}")

    # Adaptadores o núcleos que no estén en la lista oficial.
    for base, label in ((cores_dir, "núcleo"), (adapters_dir, "adaptador")):
        if not base.is_dir():
            continue
        for directory in sorted(base.iterdir()):
            if directory.is_dir() and directory.name not in EXPECTED_SKILLS:
                errors.append(
                    f"{label} inesperado: {directory.relative_to(root)}"
                )

    return passed, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="raíz del repositorio canónico (por defecto, la de este script)",
    )
    args = parser.parse_args()

    passed, errors = validate(args.root.resolve())

    for skill in passed:
        print(f"OK   {skill}: núcleo y adaptador coherentes")
    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)

    print(f"\n{len(passed)}/{len(EXPECTED_SKILLS)} Skills válidas.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
