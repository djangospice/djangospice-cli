
from dataclasses import dataclass
from pathlib import Path

from djangospice_cli.utils import safe_path


@dataclass(frozen=True)
class ProjectLayout:
    project_root: Path
    project_name: str
    project_directory: Path

    bootstrap_directory: Path
    apps_directory: Path
    config_directory: Path
    errors_directory: Path

    templates_directory: Path
    static_directory: Path
    assets_directory: Path
    media_directory: Path
    requirements_directory: Path


class ProjectLayoutResolver:

    @staticmethod
    def resolve(project_root: Path, project_name: str, *, in_place: bool = False) -> ProjectLayout:

        project_root = Path(project_root).resolve()

        if in_place:
            project_directory = project_root
        else:
            project_directory = safe_path(
                project_root,
                project_name,
            )

        def directory(name):
            return safe_path(project_directory, name)

        return ProjectLayout(
            project_root=project_root,
            project_name=project_name,
            project_directory=project_directory,

            bootstrap_directory=directory("bootstrap"),
            apps_directory=directory("apps"),
            assets_directory=directory("assets"),
            config_directory=directory("config"),
            errors_directory=directory("errors"),

            templates_directory=directory("templates"),
            static_directory=directory("static"),
            media_directory=directory("media"),
            requirements_directory=directory("requirements"),
        )
