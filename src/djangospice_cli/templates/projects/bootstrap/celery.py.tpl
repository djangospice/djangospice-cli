"""Celery application configuration."""

import os
from celery import Celery


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.local")

app = Celery("$project_module")

app.config_from_object("django.conf:settings", namespace="CELERY")

# Load task modules from all registered Django app configs.
app.autodiscover_tasks()
app.set_default()