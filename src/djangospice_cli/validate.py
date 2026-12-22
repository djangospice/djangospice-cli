import re
import click
import keyword


def validate_name(value: str) -> str:

    value = value.strip()

    if not value:
        raise ValueError("Plugin name cannot be empty.")

    # Normalize distribution-style hyphens into Python identifiers.
    parts = value.split(".")

    if any(not part for part in parts):
        raise ValueError(
            "Plugin name cannot contain empty namespace components."
        )

    for part in parts:
        normalized = part.replace("-", "_")

        if not normalized.isidentifier() or keyword.iskeyword(normalized):
            raise ValueError(
                "Each plugin name component must be a valid Python "
                "identifier and cannot be a Python keyword."
            )

    return value


def validate_version(version: str) -> str:
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        raise click.BadParameter("Version must follow semantic versioning (e.g., 0.1.0).")
    return version


def validate_email(email: str) -> str:
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise click.BadParameter("Invalid email format.")
    return email