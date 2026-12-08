import click

from djangospice_cli.exceptions import ProjectNotFoundError
from djangospice_cli.helpers import (
    get_project_context,
    run_django_command,
)


class Django(click.Group):
    """
    Click group that supports Django management command passthrough.

    Registered Djangospice commands take precedence. Unknown commands
    are forwarded directly to Django's manage.py using the project's
    Python interpreter.
    """

    def get_command(self, ctx, cmd_name):
        # Resolve native Djangospice commands first.
        command = super().get_command(ctx, cmd_name)

        if command is not None:
            return command

        # Forward unknown commands to Django.
        return click.Command(
            name=cmd_name,
            callback=self.execute_django_command,
            context_settings={
                "ignore_unknown_options": True,
                "allow_extra_args": True,
            },
            add_help_option=False,
        )

    @staticmethod
    @click.pass_context
    def execute_django_command(ctx):
        try:
            project = get_project_context()

            result = run_django_command(
                args=[
                    ctx.info_name,
                    *ctx.args,
                ],
                project=project,
                check=False,
            )

            if result.returncode:
                raise click.exceptions.Exit(result.returncode)

        except ProjectNotFoundError as exc:
            raise click.ClickException(str(exc)) from exc