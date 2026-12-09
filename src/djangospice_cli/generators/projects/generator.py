import stat

from django.core.management.utils import get_random_secret_key

from djangospice_cli.generators.generator import Generator

from .mapping import (
    APPLICATION_FILES,
    PROJECT_FILES
)
from .layout import ProjectLayoutResolver


class ProjectGenerator(Generator):

    generator_name = "project"
    description = "Create a Djangospice project."

    template_directory = "projects"
    default_template = "manage.py.tpl"
    apps_directory = "apps"
    bin_directory = "bin"

    DEFAULT_APPLICATIONS = (
        "users",
        "home",
    )

    DEFAULT_INTEGRATIONS = (
        "whitenoise",
    )

    def __init__(
        self,
        project_root=None,
        name=None,
        *,
        applications=None,
        integrations=None,
        force=False,
        dry_run=False,
        in_place=False,
        **options,
    ):
        super().__init__(
            project_root=project_root,
            name=name,
            force=force,
            dry_run=dry_run,
            **options,
        )

        self.in_place = in_place

        if not self.artifact_name:
            raise ValueError("A project name is required.")

        self.applications = tuple(
            applications or self.DEFAULT_APPLICATIONS
        )

        self.integrations = tuple(
            integrations or self.DEFAULT_INTEGRATIONS
        )

        self.layout = None

    def context(self):
        context = super().context()

        context.update({
            "project_name": self.artifact_name,
            "project_module": self.file_name,
            "project_slug": self.kebab_name,
        })

        return context

    def _prepare_project_files(self):

        for target, template in PROJECT_FILES.items():

            content = self.render_template(template)

            self.prepare_artifact(
                self.layout.project_directory / target,
                content,
            )

    def _prepare_environment(self):

        content = self.render_template(".env-example.tpl")

        replacements = {
            "DJANGO_SECRET_KEY": get_random_secret_key(),
            "DATABASE_NAME": self.artifact_name,
        }

        lines = []

        for line in content.splitlines():

            key, separator, value = line.partition("=")

            if separator and key in replacements:
                line = f"{key}={replacements[key]}"

            lines.append(line)

        env_content = "\n".join(lines) + "\n"

        self.prepare_artifact(
            self.layout.project_directory / ".env",
            env_content,
        )

    def _prepare_bin_files(self):

        source_directory = (
            self.builtin_templates_path
            / self.template_directory
            / self.bin_directory
        )

        if not source_directory.is_dir():
            return

        for source_file in source_directory.rglob("*"):

            if not source_file.is_file():
                continue

            relative_path = source_file.relative_to(
                source_directory
            )

            target = (
                self.layout.project_directory
                / self.bin_directory
                / relative_path
            )

            content = source_file.read_text(encoding="utf-8")
            mode = stat.S_IMODE(source_file.stat().st_mode)

            self.prepare_artifact(
                target,
                content,
                mode=mode,
            )

    def _prepare_application(self, app_name):

        if app_name not in APPLICATION_FILES:
            raise ValueError(
                f"No application template mapping exists for '{app_name}'."
            )

        app_context = {
            "app_name": app_name,
            "app_module": app_name,
        }

        for filename in APPLICATION_FILES[app_name]:

            template = f"{self.apps_directory}/{app_name}/{filename}.tpl"

            content = self.render_template(
                template,
                **app_context,
            )

            self.prepare_artifact(
                self.layout.apps_directory / app_name / filename,
                content,
            )

    def _prepare_directories(self):

        directories = (
            self.layout.apps_directory,
            self.layout.templates_directory,
            self.layout.static_directory,
            self.layout.media_directory,
            self.layout.assets_directory,
        )

        for directory in directories:
            self.prepare_artifact(directory / ".gitkeep", "")

    def generate(self):

        self.layout = ProjectLayoutResolver.resolve(
            project_root=self.project_root,
            project_name=self.artifact_name,
            in_place=self.in_place,
        )

        if (
            self.layout.project_directory.exists()
            and not self.force
            and not self.in_place
        ):
            raise FileExistsError(
                f"Project directory already exists: "
                f"{self.layout.project_directory}"
            )

        self._prepare_project_files()
        self._prepare_environment()
        self._prepare_bin_files()
        self._prepare_directories()

        for app_name in self.applications:
            self._prepare_application(app_name)

        return self.result()