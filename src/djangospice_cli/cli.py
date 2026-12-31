
import click

from importlib.metadata import version, PackageNotFoundError

from .commands.django import Django
from .commands.project import create_project
from .commands.info import project_info
from .commands.serve import run_app
from .commands.workers import queue_work, schedule_work, schedule_beat
from .commands.install import install_dev, install_prod
from .commands.make import register_make_commands
from .commands.plugin import  register_plugin_commands
from .commands.deploy import  register_deploy_commands


def get_version():
    try:
        return version("djangospice-cli")
    except PackageNotFoundError:
        return "development"


def print_banner():
    click.secho("Djangospice", fg="cyan", bold=True)
    click.secho(
        f"CLI v{get_version()}",
        fg="white",
    )
    click.secho(
        "The application runtime for Djangospice.",
        fg="bright_black",
    )
    click.echo()


@click.group(cls=Django, invoke_without_command=True)
@click.version_option(
    package_name="djangospice-cli",
    prog_name="Djangospice",
)
@click.pass_context
def cli(ctx):
    """
    Djangospice command-line interface.
    """
    if ctx.invoked_subcommand is None:
        print_banner()


commands = [
    create_project,
    project_info,
    run_app,
    queue_work,
    schedule_work,
    schedule_beat,
    install_dev,
    install_prod,
]

for command in commands:
    cli.add_command(command)

register_make_commands(cli)
register_plugin_commands(cli)
register_deploy_commands(cli)