from dataclasses import dataclass, field


@dataclass(frozen=True)
class AppFiles:
    """Defines the files and directories of an application."""

    files: dict[str, str] = field(default_factory=dict)
    templates: dict[str, str] = field(default_factory=dict)
    builtin_templates: dict[str, str] = field(default_factory=dict)

    @classmethod
    def resolve(cls, minimal=False):
        files = {
            "__init__.py": "",
            "urls.py": "",
        }

        templates = {
            "apps.py": "apps.py.tpl",
        }

        builtin_templates = {
            "schedule.py": "modules/schedule/schedule.py.tpl",
        }

        if not minimal:
            files.update({
                "api/__init__.py": "",
                "models/__init__.py": "",
                "views/__init__.py": "",
                "forms/__init__.py": "",
                "tables/__init__.py": "",
                "filters/__init__.py": "",
                "widgets/__init__.py": "",
                "components/__init__.py": "",
                "events/__init__.py": "",
                "listeners/__init__.py": "",
                "jobs/__init__.py": "",
                "notifications/__init__.py": "",
                "mails/__init__.py": "",
                "templates/__init__.py": "",

                "templates/{app_name}/views/.gitkeep": "",
                "templates/{app_name}/widgets/.gitkeep": "",
                "templates/{app_name}/components/.gitkeep": "",
                "templates/{app_name}/mails/.gitkeep": "",

                "static/{app_name}/.gitkeep": "",
            })

        return cls(
            files=files,
            templates=templates,
            builtin_templates=builtin_templates,
        )