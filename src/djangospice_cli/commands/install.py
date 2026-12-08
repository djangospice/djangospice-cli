import subprocess
import click

from pathlib import Path

from djangospice_cli.helpers import get_active_python



def requirements(environment):
    """Install project dependencies."""

    requirements_file = (
        Path.cwd() / "requirements" / f"{environment}.txt"
    )

    if not requirements_file.exists():
        raise click.ClickException(
            f"Requirements file not found: {requirements_file}"
        )

    python = get_active_python()

    click.echo(
        f"Installing {environment} dependencies..."
    )

    click.echo(f"Python: {python}")

    try:
        subprocess.run(
            [
                python,
                "-m",
                "pip",
                "install",
                "-r",
                str(requirements_file),
            ],
            check=True,
        )

    except subprocess.CalledProcessError as exc:
        raise click.ClickException(
            f"Failed to install {environment} dependencies."
        ) from exc

    click.secho(
        f"{environment.capitalize()} dependencies installed successfully.",
        fg="green",
    )


@click.command("install:dev")
def install_dev():
    """Install development dependencies."""
    requirements("development")


@click.command("install:prod")
def install_prod():
    """Install production dependencies."""
    requirements("production")
