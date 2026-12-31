
from djangospice_cli.utils import safe_path
from djangospice_cli.generators.generator import Generator
from djangospice_cli.generators.decorators import register_generator

from .files import AppFiles


@register_generator
class AppGenerator(Generator):
    name = "app"
    command = "make:app"
    description = "Create a Djangospice application."

    template_directory = "apps"
    default_template = "apps.py.tpl"
    apps_directory = "apps"

    def generate(self):
        """
        Generate an application from its AppFiles definition.

        Supports:
            --minimal: Generate only essential application files.
            Default:   Generate the complete application structure.

        All files are staged as artifacts. Filesystem writes are
        handled separately by GeneratorManager.
        """

        apps_root = safe_path(
            self.project_root,
            self.apps_directory,
        )

        app_path = safe_path(
            apps_root,
            self.file_name,
        )

        if app_path.exists() and not self.force:
            raise FileExistsError(
                f"Application already exists: {app_path}. "
                "Use --force to overwrite its generated files."
            )

        app_files = AppFiles.resolve(
            minimal=self.options.get("minimal", False),
        )

        targets = []

        # Ensure the apps package is initialized.
        apps_init = safe_path(
            apps_root,
            "__init__.py",
        )

        if not apps_init.exists():
            targets.append(
                self.prepare_artifact(apps_init, "")
            )

        # Prepare ordinary files.
        for filename, content in app_files.files.items():
            filename = filename.format(
                app_name=self.file_name,
            )

            target = safe_path(app_path, filename)

            targets.append(
                self.prepare_artifact(target, content)
            )

        # Render application templates.
        for filename, template in app_files.templates.items():
            filename = filename.format(
                app_name=self.file_name,
            )

            target = safe_path(app_path, filename)

            content = self.render_template(template)

            targets.append(
                self.prepare_artifact(target, content)
            )

        # Render Djangospice built-in templates.
        for filename, template in app_files.builtin_templates.items():
            filename = filename.format(
                app_name=self.file_name,
            )

            template_path = safe_path(
                self.builtin_templates_path,
                template,
            )

            target = safe_path(app_path, filename)

            content = self.render_template(template_path)

            targets.append(
                self.prepare_artifact(target, content)
            )

        return self.result(targets)
