from dataclasses import dataclass

from djangospice_cli.utils import pascal_case


@dataclass(frozen=True)
class PluginNames:
    module_name: str
    namespace: str | None
    short_name: str
    pkg_name: str
    repo_name: str
    class_name: str
    app_label: str


class PluginNaming:

    @classmethod
    def resolve(cls, name: str) -> PluginNames:
        if not name or not name.strip():
            raise ValueError("Plugin name cannot be empty.")

        normalized = name.strip().lower().replace("-", "_")
        parts = normalized.split(".")

        if any(
            not part or not part.isidentifier()
            for part in parts
        ):
            raise ValueError(
                f"Invalid plugin name: '{name}'. "
                "Use valid Python identifiers separated by dots, "
                "hyphens, or underscores."
            )

        module_name = ".".join(parts)
        short_name = parts[-1]
        pkg_name = "_".join(parts)

        return PluginNames(
            module_name=module_name,
            namespace=".".join(parts[:-1]) or None,
            short_name=short_name,
            pkg_name=pkg_name,
            repo_name=pkg_name.replace("_", "-"),
            class_name=pascal_case("_".join(parts)),
            app_label=pkg_name,
        )