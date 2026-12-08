import click

from djangospice_cli.exceptions import ProjectNotFoundError
from djangospice_cli.helpers import  get_project_context, get_project_info


@click.command("info")
def project_info():
    """
    Display information about the current Djangospice project.
    """

    try:
        project = get_project_context()
    except ProjectNotFoundError as exc:
        raise click.ClickException(str(exc))

    info = get_project_info(project)

    click.secho(
        "\nDjangospice Project",
        fg="green",
        bold=True,
    )

    click.echo()

    click.echo(f"Project root:       {info.root}")
    click.echo(f"Manage.py:          {info.manage}")
    click.echo(f"Python executable:  {info.python}")
    click.echo(f"Environment:        {info.environment}")
    click.echo(f"Python version:     {info.python_version or 'Unavailable'}")
    click.echo(f"Django version:     {info.django_version or 'Not installed'}")

    click.echo()