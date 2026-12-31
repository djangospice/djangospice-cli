import stat
from .base import DeploymentGenerator


class BinGenerator(DeploymentGenerator):

    name = "deploy"
    command = "deploy:bin"
    description = "Generate project executable scripts."

    bin_directory = "bin"

    # Template files mapped to the project root.
    ROOT_FILES = {
        "server.py",
    }

    def get_target_path(self, source_file, relative_path):

        if relative_path.as_posix() in self.ROOT_FILES:
            return self.project_root / relative_path.name

        return (
            self.project_root
            / self.bin_directory
            / relative_path
        )

    def prepare_files(self):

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

            target = self.get_target_path(
                source_file,
                relative_path,
            )

            content = source_file.read_text(
                encoding="utf-8"
            )

            mode = stat.S_IMODE(
                source_file.stat().st_mode
            )

            self.prepare_artifact(
                target,
                content,
                mode=mode,
            )
