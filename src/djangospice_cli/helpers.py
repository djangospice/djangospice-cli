import os
import subprocess
import sys

from pathlib import Path

from .context import ProjectContext, ProjectInfo
from .exceptions import ProjectNotFoundError


def find_project_root(start_dir: Path = None) -> Path | None:
    """
    Walks up from start_dir until a folder containing manage.py is found.
    Returns the absolute path as a Path object or None if not found.
    """
    if start_dir is None:
        start_dir = Path.cwd()

    current_dir = start_dir.resolve()

    while True:
        manage_path = current_dir / "manage.py"
        if manage_path.exists():
            return current_dir

        parent_dir = current_dir.parent
        if parent_dir == current_dir:
            return None
        current_dir = parent_dir


def get_active_python():
    """
    Return the interpreter of the developer's activated environment.
    """
    virtual_env = os.environ.get("VIRTUAL_ENV")

    if not virtual_env:
        return None

    executable = (
        Path(virtual_env)
        / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    )

    if executable.is_file():
        return executable

    return None


def get_project_python(project_root):
    """
    Resolve the Python interpreter for a project.

    Priority:
        1. Activated virtual environment
        2. Project .venv
        3. Project venv
        4. System Python
    """

    # 1. Activated environment
    python = get_active_python()

    if python:
        return python

    # 2. Project virtual environments
    environments = (".venv", "venv")

    for environment in environments:
        executable = (
            Path(project_root)
            / environment
            / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        )

        if executable.is_file():
            return executable

    # 3. System Python
    return Path(sys.executable)


def get_environment_type(project_root, python):
    """
    Identify the resolved Python environment.
    """
    python = Path(python).resolve()

    active_python = get_active_python()

    if active_python and active_python.resolve() == python:
        return "activated"

    for environment in (".venv", "venv"):
        executable = (
            Path(project_root)
            / environment
            / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        )

        if executable.is_file() and executable.resolve() == python:
            return "project"

    return "system"


def get_project_context(start=None, required=True):
    """
    Discover the project and resolve its execution environment.
    """
    root = find_project_root(start)

    if root is None:
        if required:
            raise ProjectNotFoundError(
                "No Django project found. "
                "Run this command from a directory containing manage.py."
            )

        return None

    python = get_project_python(root)
    environment = get_environment_type(root, python)

    return ProjectContext(
        root=root,
        python=python,
        environment=environment
    )


def get_project_info(project: ProjectContext):
    """
    Collect runtime information about a Django project.
    """

    result = subprocess.run(
        [
            str(project.python),
            "-c",
            (
                "import sys; "
                "print(sys.version.split()[0]); "
                "import django; "
                "print(django.get_version())"
            ),
        ],
        cwd=project.root,
        capture_output=True,
        text=True,
    )

    python_version = None
    django_version = None

    if result.returncode == 0:
        versions = result.stdout.strip().splitlines()

        if len(versions) >= 2:
            python_version, django_version = versions[:2]

    return ProjectInfo(
        root=project.root,
        manage=project.manage_py,
        python=project.python,
        environment=project.environment,
        python_version=python_version,
        django_version=django_version,
    )


def run_django_command(args, project=None, **kwargs):
    """
    Execute a Django management command using the project's interpreter.
    """

    project = project or get_project_context()

    command = [
        str(project.python),
        str(project.manage_py),
        *args,
    ]

    return subprocess.run(
        command,
        cwd=project.root,
        **kwargs,
    )



