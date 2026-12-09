
import click
from djangospice_cli.generators.conf import MODEL_GENERATORS,TEMPLATE_GENERATORS
from djangospice_cli.generators.manager import GeneratorManager
from djangospice_cli.generators.registry import registry


def execute_make_command(
    generator,
    name,
    *,
    app_name=None,
    path=None,
    force=False,
    dry_run=False,
    namespace=None,
    source_template=None,
    generate_template=False,
    with_template=False,
    template_path=None,
    listener_name=None,
    event_name=None,
    model=None,
    minimal=False,
):
    """
    Execute a generator.

    Shared execution logic for:
        djangospice make model Student
        djangospice make:model Student
    """

    generator = generator.lower()

    # Validate generator registration.
    if not registry.get(generator):
        raise click.ClickException(
            f"Unknown generator '{generator}'. "
            "Use 'djangospice make --list' to see available generators."
        )

    # Template generation validation.
    if generate_template and with_template:
        raise click.UsageError(
            "Use either --template or --with-template, not both."
        )

    if (
        generate_template or with_template or template_path
    ) and generator not in TEMPLATE_GENERATORS:
        raise click.UsageError(
            "Template generation is supported by views, widgets "
            "and components."
        )

    # Model binding validation.
    if model and generator not in MODEL_GENERATORS:
        raise click.UsageError(
            "--model can only be used with form, table and filter generators."
        )

    if generator in MODEL_GENERATORS and not model:
        raise click.UsageError(
            f"The {generator} generator requires --model. "
            f"Example: djangospice make:{generator} My{generator.title()} "
            "--app myapp --model MyModel"
        )

    # Event and listener validation.
    if listener_name and generator != "event":
        raise click.UsageError(
            "--listener can only be used with the event generator."
        )

    if event_name and generator != "listener":
        raise click.UsageError(
            "--event can only be used with the listener generator."
        )

    if listener_name and event_name:
        raise click.UsageError(
            "Use either --listener or --event, not both."
        )

    manager = GeneratorManager()

    try:
        result = manager.generate(
            generator,
            name,
            app=app_name,
            path=path,
            force=force,
            dry_run=dry_run,
            namespace=namespace,
            template=source_template,
            generate_template=generate_template,
            with_template=with_template,
            template_path=template_path,
            listener=listener_name,
            event=event_name,
            model=model,
            minimal=minimal,
        )

    except Exception as exc:
        raise click.ClickException(
            f"Generator execution failed. {exc}"
        ) from exc

    if dry_run:
        click.echo("Files that would be generated:")

    for file_path in result.get("files", []):
        click.echo(f"  {file_path}")

    if not dry_run:
        click.secho(
            "Generation completed.",
            fg="green",
        )

    return result


def create_make_command(generator_name):
    """
    Create a dedicated make:<generator> Click command.

    Example:
        make:model Student
        make:mail WelcomeMail
        make:app admissions --minimal
    """

    def command(
        ctx,
        name,
        app_name,
        path,
        force,
        dry_run,
        namespace,
        source_template,
        generate_template,
        with_template,
        template_path,
        listener_name,
        event_name,
        model,
        minimal=False,
    ):
        return execute_make_command(
            generator_name,
            name,
            app_name=app_name,
            path=path,
            force=force,
            dry_run=dry_run,
            namespace=namespace,
            source_template=source_template,
            generate_template=generate_template,
            with_template=with_template,
            template_path=template_path,
            listener_name=listener_name,
            event_name=event_name,
            model=model,
            minimal=minimal,
        )

    decorators = [
        click.argument("name"),
        click.option("--app", "app_name", help="Target application."),
        click.option(
            "--path",
            type=click.Path(file_okay=False),
            help="Custom output directory.",
        ),
        click.option(
            "--force",
            is_flag=True,
            help="Overwrite existing files.",
        ),
        click.option(
            "--dry-run",
            is_flag=True,
            help="Preview generated files without writing.",
        ),
        click.option("--namespace", help="Optional namespace."),
        click.option(
            "--source-template",
            type=click.Path(exists=True, dir_okay=False),
            help="Custom source scaffold template file.",
        ),
        click.option(
            "--template",
            "generate_template",
            is_flag=True,
            help="Generate only the companion template.",
        ),
        click.option(
            "--with-template",
            is_flag=True,
            help="Generate artifact and companion template.",
        ),
        click.option(
            "--template-path",
            type=click.Path(file_okay=False),
            help="Output directory for companion template.",
        ),
        click.option(
            "--listener",
            "listener_name",
            help="Also generate a listener for this event.",
        ),
        click.option(
            "--event",
            "event_name",
            help="Also generate an associated event for this listener.",
        ),
        click.option(
            "--model",
            help="Associated model for form, table or filter.",
        ),
        click.pass_context,
    ]

    # App-specific options.
    if generator_name == "app":
        decorators.append(
            click.option(
                "--minimal",
                is_flag=True,
                default=False,
                help="Generate only the essential application files.",
            )
        )

    for decorator in reversed(decorators):
        command = decorator(command)

    return click.command(
        name=f"make:{generator_name}",
        help=f"Generate a Djangospice {generator_name}.",
    )(command)


def register_make_commands(cli):
    """
    Register make:<generator> commands dynamically.

    The generator registry is the single source of truth.
    """

    for generator_name in sorted(registry.all().keys()):

        command_name = f"make:{generator_name}"

        # Avoid duplicate registration.
        if command_name in cli.commands:
            continue

        cli.add_command(
            create_make_command(generator_name),
            name=command_name,
        )

