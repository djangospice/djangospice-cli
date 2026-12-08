from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectContext:
    root: Path
    python: Path
    environment: str

    @property
    def manage_py(self):
        return self.root / "manage.py"


@dataclass(frozen=True)
class ProjectInfo:
    root: Path
    manage: Path
    python: Path
    environment: str
    python_version: str | None = None
    django_version: str | None = None