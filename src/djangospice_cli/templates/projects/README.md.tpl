# $project_name

A Django application powered by [Djangospice](https://github.com/djangospice/djangospice).

## Requirements

- Python 3.12+
- Node.js and npm
- PostgreSQL (or another supported database)
- Redis (for background jobs and realtime features)

## Getting Started

### 1. Clone the project

```bash
git clone <repository-url>
cd $project_slug
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install Python dependencies

For development:

```bash
pip install -r requirements/development.txt
```

For production:

```bash
pip install -r requirements/production.txt
```

### 4. Install frontend dependencies

```bash
npm install
```

### 5. Configure environment variables

Copy `.env-example` to `.env` if it does not already exist.

Configure the required environment variables, including:

- Database connection
- Redis connection
- Allowed hosts
- Django settings module

For local development:

```env
DJANGO_SETTINGS_MODULE=config.settings.local
```

For production:

```env
DJANGO_SETTINGS_MODULE=config.settings.production
```

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Build frontend assets

For development:

```bash
npm run dev
```

For production:

```bash
npm run build
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open [http://localhost:8000](http://localhost:8000).

## Project Structure

```text
$project_slug/
│
├── apps/
│   ├── users/
│   └── home/
│
├── assets/
│
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── api.py
│   │   ├── apps.py
│   │   ├── base.py
│   │   ├── local.py
│   │   ├── production.py
│   │   └── test.py
│   ├── __init__.py
│   ├── asgi.py
│   ├── routes.py
│   ├── tasks.py
│   └── wsgi.py
│
├── errors/
│   ├── __init__.py
│   ├── exceptions.py
│   ├── handlers.py
│   └── middleware.py
│
├── media/
│
├── requirements/
│   ├── base.txt
│   ├── development.txt
│   └── production.txt
│
├── static/
├── templates/
│
├── .env
├── .env-example
├── .gitignore
├── .editorconfig
├── .gitattributes
│
├── manage.py
├── package.json
├── vite.config.js
└── README.md
```

### Important directories and files

| Path               | Purpose                                                  |
| ------------------ | -------------------------------------------------------- |
| `apps/`            | Project applications                                     |
| `assets/`          | Frontend source assets                                   |
| `config/settings/` | Environment-specific Django settings                     |
| `errors/`          | Error handling, exceptions and middleware                |
| `media/`           | User-uploaded files                                      |
| `requirements/`    | Python dependency definitions                            |
| `static/`          | Collected static files                                   |
| `templates/`       | Project-level Django templates                           |
| `manage.py`        | Django management entry point                            |

## Configuration

Djangospice projects use separate Django settings modules.

| Module                       | Purpose                  |
| ---------------------------- | ------------------------ |
| `config.settings.base`       | Shared project settings  |
| `config.settings.apps`       | Application registration |
| `config.settings.api`        | API-specific settings    |
| `config.settings.local`      | Local development        |
| `config.settings.production` | Production deployment    |
| `config.settings.test`       | Automated testing        |

The active settings module is controlled through `DJANGO_SETTINGS_MODULE` in `.env`.

Local development:

```env
DJANGO_SETTINGS_MODULE=config.settings.local
```

Production:

```env
DJANGO_SETTINGS_MODULE=config.settings.production
```

## Applications

Project applications live inside the `apps/` directory.

Djangospice applications use `djangospice.package.AppConfig` as their application configuration base.

Applications inheriting from this class are discovered and registered automatically through the Djangospice package registration mechanism.

You do not need to register these applications manually in `config/settings/apps.py`.

### Standard application structure

A standard Djangospice application follows this structure:

```text
apps/
└── example/
    ├── __init__.py
    ├── apps.py
    ├── urls.py
    ├── schedule.py
    │
    ├── api/
    │   └── __init__.py
    ├── models/
    │   └── __init__.py
    ├── views/
    │   └── __init__.py
    ├── widgets/
    │   └── __init__.py
    ├── components/
    │   └── __init__.py
    ├── events/
    │   └── __init__.py
    ├── listeners/
    │   └── __init__.py
    ├── jobs/
    │   └── __init__.py
    ├── notifications/
    │   └── __init__.py
    ├── mails/
    │   └── __init__.py
    │
    └── templates/
        ├── views/
        ├── widgets/
        ├── components/
        └── mails/
```

Applications can also be generated in minimal mode, which creates only the essential application files.

## Dependencies

Python dependencies are organized into three files.

| File                           | Purpose                    |
| ------------------------------ | -------------------------- |
| `requirements/base.txt`        | Shared Python dependencies |
| `requirements/development.txt` | Development dependencies   |
| `requirements/production.txt`  | Production dependencies    |

Development and production dependency files should include the shared dependencies defined in `base.txt`.

## Background Jobs and Scheduling

Djangospice uses Celery and Redis for background job processing and scheduled job execution.

The background processing architecture separates ordinary queued jobs from scheduled jobs.

### Queue

The `queue` service processes background jobs dispatched to the queue.

Start the worker:

```bash
djangospice queue:work
```

### Scheduler

The `scheduler` service runs Celery Beat and publishes scheduled jobs when their configured execution times are reached.

Start it:

```bash
djangospice schedule:beat
```

### Schedule

The `schedule` service executes scheduled jobs that have already been published by the scheduler.

Start it:

```bash
djangospice schedule:work
```

### Service responsibilities

| Service     | Responsibility                            |
| ----------- | ----------------------------------------- |
| `queue`     | Executes ordinary background jobs         |
| `scheduler` | Publishes due schedules using Celery Beat |
| `schedule`  | Executes published scheduled jobs         |

Ensure Redis is running and correctly configured before starting background workers or scheduling services.

## Testing

Run Django's test suite:

```bash
python manage.py test
```

If pytest is installed:

```bash
pytest
```

## License

Specify the project's license here.
