import click

from djangospice_cli.tasks import run_worker, run_beat


@click.command("queue:work")
@click.option(
    "--queue",
    "queue_name",
    show_default=True,
    help="Name of the queue to consume.",
)
@click.option(
    "--concurrency",
    type=click.IntRange(min=1),
    default=4,
    show_default=True,
    help="Number of worker processes on Linux.",
)
@click.option(
    "--loglevel",
    default="INFO",
    show_default=True,
    type=click.Choice(
        ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        case_sensitive=False,
    ),
)
def queue_work(queue_name, concurrency, loglevel):
    """Start the Djangospice queue worker."""
    run_worker(
        queue_name=queue_name,
        concurrency=concurrency,
        loglevel=loglevel,
        worker_name="Djangospice queue worker",
    )


@click.command("schedule:work")
@click.option(
    "--queue",
    "queue_name",
    default="schedule",
    show_default=True,
    help="Name of the queue to consume.",
)
@click.option(
    "--concurrency",
    type=click.IntRange(min=1),
    default=4,
    show_default=True,
    help="Number of worker processes on Linux.",
)
@click.option(
    "--loglevel",
    default="INFO",
    show_default=True,
    type=click.Choice(
        ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        case_sensitive=False,
    ),
)

def schedule_work(queue_name, concurrency, loglevel):
    """Start the Djangospice schedule worker."""
    run_worker(
        queue_name=queue_name,
        concurrency=concurrency,
        loglevel=loglevel,
        worker_name="Djangospice schedule worker",
    )


@click.command("schedule:publish")
@click.option(
    "--loglevel",
    default="INFO",
    show_default=True,
    type=click.Choice(
        ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        case_sensitive=False,
    ),
)
def schedule_publish(loglevel):
    """Start the Djangospice scheduling service."""
    run_beat(loglevel)

