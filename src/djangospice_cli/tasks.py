import platform
import click
from celery.app.utils import find_app
from celery.apps.beat import Beat


CELERY_APP_PATH = "config.tasks"
CELERY_QUEUE_NAME = "celery"


def run_worker(
    *,
    queue_name,
    concurrency=4,
    loglevel="INFO",
    without_gossip=True,
    without_mingle=True,
    worker_name=None,
):
    """
    Start a Celery worker with platform-specific configuration.

    Windows uses the solo pool. Other platforms use the configured
    concurrency value and Celery's default pool.
    """
    try:
        app_path=CELERY_APP_PATH

        if queue_name is None:
            queue_name = CELERY_QUEUE_NAME

        celery_app = find_app(app_path)

        worker_options = {
            "queues": [queue_name],
            "loglevel": loglevel.upper(),
            "without_gossip": without_gossip,
            "without_mingle": without_mingle,
        }

        if platform.system() == "Windows":
            worker_options["pool"] = "solo"
        else:
            worker_options["concurrency"] = concurrency

        description = worker_name or "Djangospice worker"

        click.echo(
            f"Starting {description} for queue: {queue_name}"
        )
        click.echo(f"Task application: {app_path}")

        celery_app.Worker(**worker_options).start()

    except KeyboardInterrupt:
        click.echo(f"\n{description} stopped.")

    except click.ClickException:
        raise

    except Exception as exc:
        raise click.ClickException(
            f"Unable to start {description.lower()}: {exc}"
        ) from exc



def run_beat(loglevel: str):
  
    try:
        app_path=CELERY_APP_PATH
        
        celery_app = find_app(app_path)

        click.echo("Starting Djangospice scheduler service.")
        click.echo(f"Task application: {app_path}")

        Beat(app=celery_app, loglevel=loglevel.upper()).run()

    except KeyboardInterrupt:
        click.echo("\nDjangospice scheduler stopped.")

    except Exception as exc:
        raise click.ClickException(
            f"Unable to start Djangospice scheduler: {exc}"
        ) from exc