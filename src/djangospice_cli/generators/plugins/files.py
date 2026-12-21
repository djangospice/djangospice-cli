from dataclasses import dataclass, field


@dataclass(frozen=True)
class PluginFiles:
    """Defines the files and directories of a plugin."""

    files: dict[str, str] = field(default_factory=dict)
    templates: dict[str, str] = field(default_factory=dict)
    builtin_templates: dict[str, str] = field(default_factory=dict)

    @classmethod
    def resolve(cls, minimal=False):
        files = {
            "migrations/__init__.py": "",
        }

        templates = {
            "__init__.py": "package/__init__.py.tpl",
            "apps.py": "package/apps.py.tpl",
        }

        builtin_templates = {
            "schedule.py": "modules/schedule/schedule.py.tpl",
        }

        if not minimal:
            files.update({
                "models/.gitkeep": "",
                "events/.gitkeep": "",
                "listeners/.gitkeep": "",
                "jobs/.gitkeep": "",
                "notifications/.gitkeep": "",
                "mails/.gitkeep": "",
                "views/.gitkeep": "",
                "widgets/.gitkeep": "",
                "components/.gitkeep": "",
                "forms/.gitkeep": "",
                "filters/.gitkeep": "",
                "templates/.gitkeep": "",
                "static/.gitkeep": "",
            })

        return cls(
            files=files,
            templates=templates,
            builtin_templates=builtin_templates,
        )