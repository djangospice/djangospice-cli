PROJECT_FILES = {
    "manage.py": "manage.py.tpl",
    "server.py": "server.py.tpl",
    "README.md": "README.md.tpl",
    ".editorconfig": ".editorconfig.tpl",
    ".gitattributes": ".gitattributes.tpl",
    ".gitignore": ".gitignore.tpl",
    ".env-example": ".env-example.tpl",

    "package.json": "package.json.tpl",
    "vite.config.js": "vite.config.js.tpl",

    "templates/base.html": "templates/base.html.tpl",

    "bootstrap/__init__.py": "bootstrap/__init__.py.tpl",
    "bootstrap/celery.py": "bootstrap/celery.py.tpl",
    "bootstrap/routes.py": "bootstrap/routes.py.tpl",
    "bootstrap/asgi.py": "bootstrap/asgi.py.tpl",
    "bootstrap/wsgi.py": "bootstrap/wsgi.py.tpl",

    "config/__init__.py": "config/__init__.py.tpl",
    "config/base.py": "config/base.py.tpl",
    "config/apps.py": "config/apps.py.tpl",
    "config/api.py": "config/api.py.tpl",
    "config/local.py": "config/local.py.tpl",
    "config/production.py": "config/production.py.tpl",
    "config/test.py": "config/test.py.tpl",

    "errors/__init__.py": "errors/__init__.py.tpl",
    "errors/middleware.py": "errors/middleware.py.tpl",
    "errors/handlers.py": "errors/handlers.py.tpl",
    "errors/exceptions.py": "errors/exceptions.py.tpl",

    "requirements/base.txt": "requirements/base.txt.tpl",
    "requirements/production.txt": "requirements/production.txt.tpl",
    "requirements/development.txt": "requirements/development.txt.tpl",

    "static/js/app.js": "static/js/app.js.tpl",
    "static/js/libs.js": "static/js/libs.js.tpl",
    "static/css/app.css": "static/css/app.css.tpl",
    "static/css/theme.css": "static/css/theme.css.tpl",
}


APPLICATION_FILES = {
    "users": (
        "__init__.py",
        "apps.py",
        "models.py",
        "services.py",
        "admin.py",
        "api/__init__.py",
        "api/router.py",
        "api/urls.py",
        "migrations/__init__.py",
        "migrations/0001_initial.py",
        "management/__init__.py",
        "management/commands/__init__.py",
        "management/commands/create_superuser.py",
    ),

    "home": (
        "__init__.py",
        "apps.py",
        "views.py",
        "urls.py",
        "templates/home/index.html",
        "templates/home/home.html",
    ),
}