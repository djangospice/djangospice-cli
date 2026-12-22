
from djangospice_cli.utils import safe_path
from djangospice_cli.generators.generator import Generator

from .config import PluginConfig
from .files import PluginFiles
from .layout import PluginLayoutResolver
from .naming import PluginNaming


class PluginGenerator(Generator):
    """Generate an installable Djangospice plugin."""

    project_entry_point = "djangospice"
    generator_name = "plugin"
    description = "Create a Djangospice plugin."

    template_directory = "plugins"
    default_template = "plugin.json.tpl"

    PYTHON_VERSION = "3.12"

    def __init__(
        self,
        project_root=None,
        name=None,
        *,
        config: PluginConfig,
        force=False,
        dry_run=False,
        **options,
    ):
        if not isinstance(config, PluginConfig):
            raise TypeError(
                "config must be an instance of PluginConfig."
            )

        super().__init__(
            project_root=project_root,
            name=None,
            force=force,
            dry_run=dry_run,
            **options,
        )

        self.config = config
        self.names = None
        self.layout = None

    def _resolve(self):
        self.names = PluginNaming.resolve(self.config.name)

        self.config.pkg_name = self.names.pkg_name
        self.config.repo_name = self.names.repo_name

        self.layout = PluginLayoutResolver.resolve(
            project_root=self.project_root,
            output_dir=self.config.output_dir,
            names=self.names,
        )

    def context(self):
        context = super().context()

        if self.names is None:
            return context

        package_directory = (
            self.layout.package
            .relative_to(self.layout.repository)
            .as_posix()
        )

        context.update({
            "plugin_name": self.config.name,
            "plugin_version": self.config.version,
            "plugin_description": self.config.description,
            "plugin_author": self.config.author,
            "plugin_author_email": self.config.author_email,
            "plugin_license": self.config.license,

            "module_name": self.names.module_name,
            "namespace": self.names.namespace,
            "short_name": self.names.short_name,
            "package_name": self.names.pkg_name,
            "repository_name": self.names.repo_name,

            "plugin_class_name": self.names.class_name,
            "app_label": self.names.app_label,
            "verbose_name": self.config.verbose_name,

            "python_version": self.PYTHON_VERSION,
            "package_directory": package_directory,
            "project_entry_point": self.project_entry_point,
        })

        return context

    def _render_plugin_files(self):
        """
        Resolve and render the plugin's package files.

        PluginFiles owns the structure. This method handles
        template resolution and content rendering.
        """
        plugin_files = PluginFiles.resolve(
            minimal=self.options.get("minimal", False),
        )

        files = {}

        # Ordinary files.
        files.update(plugin_files.files)

        # Plugin generator templates.
        for filename, template in plugin_files.templates.items():
            files[filename] = self.render_template(template)

        # Djangospice built-in templates.
        for filename, template in plugin_files.builtin_templates.items():
            template_path = safe_path(
                self.builtin_templates_path,
                template,
            )

            files[filename] = self.render_template(template_path)

        return files

    def _prepare_package_file(self, filename, content):
        target = safe_path(
            self.project_root,
            self.layout.package / filename,
        )

        return self.prepare_artifact(target, content)

    def _prepare_repository_file(self, filename, content):
        target = safe_path(
            self.project_root,
            self.layout.repository / filename,
        )

        return self.prepare_artifact(target, content)

    def _prepare_namespace_directories(self):
        """
        Prepare parent package initializers according to package mode.

        The final plugin package is always a regular Python package.
        """
        targets = []

        if self.config.package_mode == "namespace":
            for directory in self.layout.namespace_directories:
                initializer = safe_path(
                    self.project_root,
                    directory / "__init__.py",
                )

                if initializer.exists():
                    raise FileExistsError(
                        "Cannot create an implicit namespace package: "
                        f"{initializer} already exists."
                    )

            return targets

        if self.config.package_mode != "regular":
            raise ValueError(
                f"Unsupported package mode: "
                f"{self.config.package_mode}"
            )

        for directory in self.layout.namespace_directories:
            target = safe_path(
                self.project_root,
                directory / "__init__.py",
            )

            if not target.exists():
                targets.append(
                    self.prepare_artifact(target, "")
                )

        return targets

    def generate(self):
        self._resolve()

        if (self.layout.repository.exists() and not self.force):
            raise FileExistsError(
                f"Plugin repository already exists: "
                f"{self.layout.repository}. "
                "Use --force to overwrite generated files."
            )

        targets = []

        # Prepare namespace or regular package directories.
        targets.extend(
            self._prepare_namespace_directories()
        )

        # Generate plugin package files.
        for filename, content in self._render_plugin_files().items():
            targets.append(
                self._prepare_package_file(filename, content)
            )

        # Generate distribution-level files.
        repository_files = {
            ".gitattributes": self.render_template(
                ".gitattributes.tpl"
            ),
            ".gitignore": self.render_template(
                ".gitignore.tpl"
            ),
            "plugin.json": self.render_template(
                "plugin.json.tpl"
            ),
            "pyproject.toml": self.render_template(
                "pyproject.toml.tpl"
            ),
            "README.md": self.render_template(
                "README.md.tpl"
            ),
        }

        for filename, content in repository_files.items():
            targets.append(
                self._prepare_repository_file(filename, content)
            )

        return self.result(targets)
