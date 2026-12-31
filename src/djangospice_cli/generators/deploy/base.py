
from pathlib import Path

from djangospice_cli.generators.generator import Generator


class DeploymentGenerator(Generator):
    """Base class for project deployment generators."""

    template_directory = "deploy"

    def __init__(
        self,
        project_root=None,
        name=None,
        *,
        force=False,
        dry_run=False,
        **options,
    ):
        super().__init__(
            project_root=project_root,
            name=name,
            force=force,
            dry_run=dry_run,
            **options,
        )

        self.project_root = Path(
            project_root or Path.cwd()
        ).resolve()

    def context(self):
        context = super().context()

        context.update({
            "project_root": str(self.project_root),
            "project_name": self.project_root.name,
            "project_module": self.project_root.name.replace("-", "_"),
            "project_slug": self.project_root.name,
        })

        return context

    def generate(self):

        if not self.project_root.is_dir():
            raise FileNotFoundError(
                f"Project directory does not exist: "
                f"{self.project_root}"
            )

        self.prepare_files()

        return self.result()

    def prepare_files(self):
        raise NotImplementedError(
            "Deployment generators must implement prepare_files()."
        )
