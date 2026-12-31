from .base import DeploymentGenerator
from .mapping import DOCKER_FILES


class DockerGenerator(DeploymentGenerator):

    name = "docker"
    command = "deploy:docker"
    description = "Generate Docker deployment configuration."

    file_mapping = DOCKER_FILES

    def prepare_files(self):

        for target, configuration in self.file_mapping.items():

            content = self.render_template(
                configuration["template"]
            )

            self.prepare_artifact(
                self.project_root / target,
                content,
                mode=configuration.get("mode"),
            )
