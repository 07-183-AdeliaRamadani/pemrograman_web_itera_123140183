import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import engine_from_config
from sqlalchemy.engine import URL
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

from .assignment import Assignment  # noqa: F401
from .course import Course  # noqa: F401

configure_mappers()


def get_database_url():
    load_dotenv(Path(__file__).resolve().parents[2] / ".env")
    required = ("DB_USER", "DB_PASSWORD", "DB_NAME")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError("Konfigurasi .env belum lengkap: " + ", ".join(missing))
    return URL.create(
        "postgresql+psycopg2",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.environ["DB_NAME"],
    ).render_as_string(hide_password=False)


def includeme(config):
    settings = config.get_settings()
    settings["tm.manager_hook"] = "pyramid_tm.explicit_manager"
    config.include("pyramid_tm")
    config.include("pyramid_retry")
    engine = settings.get("dbengine") or engine_from_config(settings, "sqlalchemy.")
    session_factory = sessionmaker(bind=engine)
    config.registry["dbsession_factory"] = session_factory

    def get_dbsession(request):
        dbsession = session_factory()
        zope.sqlalchemy.register(dbsession, transaction_manager=request.tm)
        return dbsession

    config.add_request_method(get_dbsession, "dbsession", reify=True)
