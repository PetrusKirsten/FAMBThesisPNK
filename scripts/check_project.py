"""Verificações rápidas de integridade do projeto LaTeX.

Não substitui a compilação. Detecta inputs ausentes, labels repetidos,
chaves BibTeX repetidas, figuras ausentes e TODOs ainda registrados.
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEX_FILES = sorted(ROOT.rglob("*.tex"))
BIB_FILES = sorted((ROOT / "bibliografia").glob("*.bib"))
GRAPHIC_DIRS = [
    ROOT / "figuras",
    ROOT / "figuras" / "gerais",
    ROOT / "figuras" / "cap04",
    ROOT / "figuras" / "cap05",
    ROOT / "figuras" / "cap05" / "completas",
    ROOT / "figuras" / "cap06",
    ROOT / "figuras" / "cap07",
    ROOT / "figuras" / "cap08",
    ROOT / "figuras" / "apendice-cap05",
]
GRAPHIC_EXTENSIONS = (".pdf", ".png", ".jpg", ".jpeg")


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in text.splitlines())


def tex_text(path: Path) -> str:
    return strip_comments(path.read_text(encoding="utf-8"))


def existing_tex_target(raw_target: str) -> bool:
    target = Path(raw_target)
    if target.suffix != ".tex":
        target = target.with_suffix(".tex")
    return (ROOT / target).exists()


def existing_graphic(raw_target: str) -> bool:
    target = Path(raw_target)
    candidates: list[Path] = []
    if target.suffix:
        candidates.extend(directory / target for directory in GRAPHIC_DIRS)
        candidates.append(ROOT / target)
    else:
        for extension in GRAPHIC_EXTENSIONS:
            candidates.extend((directory / target).with_suffix(extension) for directory in GRAPHIC_DIRS)
            candidates.append((ROOT / target).with_suffix(extension))
    return any(candidate.exists() for candidate in candidates)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    labels: dict[str, list[Path]] = defaultdict(list)
    todo_count = 0

    input_pattern = re.compile(r"\\(?:input|include)\{([^}]+)\}")
    label_pattern = re.compile(r"\\label\{([^}]+)\}")
    graphic_pattern = re.compile(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}")

    for path in TEX_FILES:
        text = tex_text(path)
        relative = path.relative_to(ROOT)
        todo_count += len(re.findall(r"\\TODO\{|\bTODO\b", path.read_text(encoding="utf-8")))

        for target in input_pattern.findall(text):
            if not existing_tex_target(target):
                errors.append(f"Input ausente em {relative}: {target}")

        for label in label_pattern.findall(text):
            labels[label].append(relative)

        for target in graphic_pattern.findall(text):
            if not existing_graphic(target):
                errors.append(f"Figura ausente em {relative}: {target}")

    for label, paths in labels.items():
        if len(paths) > 1:
            errors.append(f"Label duplicado '{label}': {', '.join(map(str, paths))}")

    if not BIB_FILES:
        errors.append("Nenhum arquivo bibliográfico encontrado em bibliografia/")
        bib_count = 0
    else:
        bib_keys: list[str] = []
        bib_locations: dict[str, list[Path]] = defaultdict(list)
        for bib_path in BIB_FILES:
            bib_text = bib_path.read_text(encoding="utf-8")
            keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib_text, flags=re.IGNORECASE)
            bib_keys.extend(keys)
            for key in keys:
                bib_locations[key].append(bib_path.relative_to(ROOT))
        bib_count = len(bib_keys)
        repeated = sorted(key for key, count in __import__("collections").Counter(bib_keys).items() if count > 1)
        if repeated:
            details = "; ".join(
                f"{key} ({', '.join(map(str, bib_locations[key]))})"
                for key in repeated
            )
            errors.append(f"Chaves BibTeX duplicadas: {details}")

    if todo_count:
        warnings.append(f"TODOs/comentários de pendência encontrados: {todo_count}")

    print(f"Arquivos .tex verificados: {len(TEX_FILES)}")
    print(f"Labels únicos: {len(labels)}")
    print(f"Entradas BibTeX: {bib_count}")

    for warning in warnings:
        print(f"AVISO: {warning}")

    if errors:
        for error in errors:
            print(f"ERRO: {error}", file=sys.stderr)
        return 1

    print("Integridade estrutural: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
