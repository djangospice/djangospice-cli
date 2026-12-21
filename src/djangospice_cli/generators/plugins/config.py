from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Literal, Optional

from djangospice_cli.utils import verbose_case


PackageMode = Literal["regular", "namespace"]


@dataclass
class PluginConfig:
    name: str
    version: str
    author: str
    author_email: str
    license: str
    editable: bool
    output_dir: Path

    description: str = ""
    repo_name: Optional[str] = None
    pkg_name: Optional[str] = None

    package_mode: PackageMode = "regular"

    def __post_init__(self):
        if self.package_mode not in {"regular", "namespace"}:
            raise ValueError(
                "package_mode must be either 'regular' or 'namespace'."
            )

        self.output_dir = Path(self.output_dir)

    @property
    def verbose_name(self):
        return verbose_case(self.pkg_name or self.name)

    def to_dict(self) -> dict:
        data = asdict(self)

        for item in fields(self):
            value = data[item.name]

            if isinstance(value, Path):
                data[item.name] = str(value)

        return data

    @classmethod
    def from_dict(cls, data: dict):
        data = dict(data)

        if data.get("output_dir") is not None:
            data["output_dir"] = Path(data["output_dir"])

        return cls(**data)