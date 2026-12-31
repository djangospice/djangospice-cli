
import stat


BIN_FILES = {
    "server.py": {
        "template": "bin/server.py.tpl",
        "mode": stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR
        | stat.S_IRGRP | stat.S_IXGRP
        | stat.S_IROTH | stat.S_IXOTH,
    },
}


DOCKER_FILES = {
    "Dockerfile": {
        "template": "docker/Dockerfile.tpl",
    },
    "compose.yaml": {
        "template": "docker/compose.yaml.tpl",
    },
    ".dockerignore": {
        "template": "docker/.dockerignore.tpl",
    },
    "docker/entrypoint.sh": {
        "template": "docker/entrypoint.sh.tpl",
        "mode": 0o755,
    },
    "docker/nginx.conf": {
        "template": "docker/nginx.conf.tpl",
    },
    "docker.sh": {
        "template": "docker/docker.sh.tpl",
        "mode": 0o755,
    },
    "DOCKER.md": {
        "template": "docker/DOCKER.md.tpl",
    },
}
