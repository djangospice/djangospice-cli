
import click

from djangospice_cli.generators.deploy.bin import BinGenerator
from djangospice_cli.generators.deploy.docker import DockerGenerator


def execute_deployment(generator_class, force, dry_run):
    """Execute a deployment generator."""

    try:
        generator = generator_class(
            project_root=None,
            force=force,
            dry_run=dry_run,
        )

        result = generator.generate()

        if dry_run:
            click.secho(
                "\nDry run completed. No files were written.",
                fg="yellow",
                bold=True,
            )

            for filename in result["files"]:
                click.echo(f"  {filename}")

            return

        generator.commit(result)

        click.secho(
            "Deployment files generated successfully!",
            fg="green",
            bold=True,
        )

    except (ValueError, FileExistsError) as exc:
        raise click.ClickException(str(exc))


@click.command("deploy:bin")
@click.option("--force", is_flag=True)
@click.option("--dry-run", is_flag=True)
def deploy_bin(force, dry_run):
    """
    Generate project executable scripts.
    """

    execute_deployment(
        BinGenerator,
        force,
        dry_run,
    )


@click.command("deploy:docker")
@click.option("--force", is_flag=True)
@click.option("--dry-run", is_flag=True)
def deploy_docker(force, dry_run):
    """
    Generate Docker deployment files.
    """

    execute_deployment(
        DockerGenerator,
        force,
        dry_run,
    )


def register_deploy_commands(cli):
    """Register deployment commands."""

    cli.add_command(deploy_bin)
    cli.add_command(deploy_docker)
