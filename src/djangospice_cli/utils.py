from pathlib import Path
import re


def verbose_case(name: str) -> str:
    # Split by undersdjangospice or dash
    parts = re.split(r"[._-]", name)
    # Capitalize each part and join with space
    return " ".join(p.capitalize() for p in parts if p)


def snake_case(phrase: str) -> str:
    """Convert CamelCase or PascalCase to snake_case."""

    # XMLParser -> XML_Parser
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", phrase)

    # OrgUnit -> Org_Unit
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)

    return name.lower()


def pascal_case(value: str) -> str:
    """Convert a name to PascalCase."""
    parts = re.split(r"[^a-zA-Z0-9]+", value)
    return "".join(part[:1].upper() + part[1:] for part in parts if part)


def kebab_case(value: str) -> str:
    """Convert a name to kebab-case."""
    return snake_case(value).replace("_", "-")


def proper_name(value: str) -> str:
    """Validate a generated artifact name."""
    if not value or not value.strip():
        raise ValueError("A name is required.")

    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", value):
        raise ValueError(
            "Names must start with a letter and contain only "
            "letters, numbers and underscores."
        )

    return value


def safe_path(base: Path, path: str | Path) -> Path:
    """Resolve a path and prevent it escaping the base directory."""
    base = base.resolve()
    target = (base / path).resolve()

    if target != base and base not in target.parents:
        raise ValueError("The requested path is outside the project directory.")

    return target
