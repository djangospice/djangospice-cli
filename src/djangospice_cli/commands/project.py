
import click

from pathlib import Path

from djangospice_cli.generators.projects import ProjectGenerator


@click.command("new")
@click.argument("name")
@click.option("--force", is_flag=True)
@click.option("--dry-run", is_flag=True)
def create_project(name, force, dry_run):
    """
    Create a Djangospice project.
    """


    in_place = False
    path = None

    if name == ".":
        current_directory = Path.cwd()

        name = current_directory.name
        path = str(current_directory)
        in_place = True

    try:
        generator = ProjectGenerator(
            project_root=path,
            name=name,
            force=force,
            dry_run=dry_run,
            in_place=in_place,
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
            "Project created successfully!",
            fg="green",
            bold=True,
        )

        return

    except (ValueError, FileExistsError) as exc:
        raise click.ClickException(str(exc))

