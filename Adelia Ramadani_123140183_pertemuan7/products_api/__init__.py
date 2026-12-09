from pyramid.config import Configurator
from pyramid.events import NewResponse

from .models import get_database_url


def add_cors_headers(event):
    event.response.headers.update(
        {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type, Accept, Authorization",
        }
    )


def main(global_config, **settings):
    # Tests inject an isolated SQLite engine; development always uses PostgreSQL.
    if "dbengine" not in settings:
        settings["sqlalchemy.url"] = get_database_url()
    with Configurator(settings=settings) as config:
        config.include(".models")
        config.add_subscriber(add_cors_headers, NewResponse)
        config.include(".routes")
        config.scan(".views")
    return config.make_wsgi_app()
