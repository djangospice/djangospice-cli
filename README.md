# Djangospice CLI

**The command-line interface and application runtime for Djangospice.**

Djangospice CLI provides the command-line tools and runtime integration for developing, managing, and running applications built with the Djangospice framework.

It simplifies common development and operational tasks while integrating with Django's existing management infrastructure.

## Features

- **Project Management:** Create and manage Djangospice projects.
- **Development Server:** Run applications during development.
- **Django Integration:** Delegate standard management operations to Django.
- **Framework Commands:** Provide Djangospice-specific management commands.
- **Runtime Integration:** Support the execution environment required by Djangospice applications.
- **Extensible Architecture:** Allow additional commands and functionality to be introduced as the framework evolves.

## Requirements

- Python 3.12 or later
- Django

Additional dependencies are installed automatically through package management.

## Installation

Install Djangospice CLI from PyPI:

```bash
pip install djangospice-cli
```

To install the core framework and CLI together:

```bash
pip install djangospice djangospice-cli
```

## Usage

After installation, the `djangospice` command becomes available.

```bash
djangospice --help
```

### Project management

```bash
djangospice new myproject
```

### Django management operations

```bash
djangospice migrate
djangospice collectstatic
djangospice shell
```

The availability of individual commands depends on the installed CLI version and project configuration.

## Development

Clone the repository:

```bash
git clone https://github.com/djangospice/djangospice-cli.git

cd djangospice-cli
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Linux/macOS**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

## Related Projects

- [Djangospice](https://github.com/djangospice/djangospice) – Core framework.
- [Djangospice CLI](https://github.com/djangospice/djangospice-cli) – Command-line interface and runtime.

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

Please open an issue before submitting significant changes.

## License

Djangospice CLI is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Djangospice**  
Building powerful applications with Django and Python.