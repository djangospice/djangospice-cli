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

    "config/__init__.py": "config/__init__.py.tpl",
    "config/asgi.py": "config/asgi.py.tpl",
    "config/routes.py": "config/routes.py.tpl",
    "config/tasks.py": "config/tasks.py.tpl",
    "config/wsgi.py": "config/wsgi.py.tpl",

    "config/settings/__init__.py": "config/settings/__init__.py.tpl",
    "config/settings/api.py": "config/settings/api.py.tpl",
    "config/settings/apps.py": "config/settings/apps.py.tpl",
    "config/settings/base.py": "config/settings/base.py.tpl",
    "config/settings/local.py": "config/settings/local.py.tpl",
    "config/settings/production.py": "config/settings/production.py.tpl",
    "config/settings/test.py": "config/settings/test.py.tpl",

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
    "static/css/sources.css": "static/css/sources.css.tpl",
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
        "management/commands/createadmin.py",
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