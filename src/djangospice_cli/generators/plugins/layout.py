from dataclasses import dataclass
from pathlib import Path

from .naming import PluginNames


@dataclass(frozen=True)
class PluginLayout:
    output_root: Path
    repository: Path
    source: Path
    package: Path
    namespace_directories: tuple[Path, ...]


class PluginLayoutResolver:
    """Resolve plugin repository and Python package locations."""

    @staticmethod
    def resolve(project_root: Path, output_dir: Path, names: PluginNames) -> PluginLayout:

        project_root = Path(project_root).resolve()
        output_dir = Path(output_dir).expanduser()

        # Relative output directories are resolved against project_root.
        # Absolute output directories can be anywhere on the filesystem.
        output_root = (
            output_dir.resolve()
            if output_dir.is_absolute()
            else (project_root / output_dir).resolve()
        )

        repository = output_root / names.repo_name
        source = repository / "src"

        parts = names.module_name.split(".")
        package = source.joinpath(*parts)

        # Parent package directories only.
        parent_package_directories = tuple(
            source.joinpath(*parts[:index])
            for index in range(1, len(parts))
        )

        return PluginLayout(
            output_root=output_root,
            repository=repository,
            source=source,
            package=package,
            namespace_directories=parent_package_directories,
        )