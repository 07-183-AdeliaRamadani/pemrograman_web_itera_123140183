"""Konfigurasi aplikasi Pyramid dan koneksi SQLAlchemy."""

import os

from pyramid.config import Configurator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def main(global_config, **settings):
    """Buat aplikasi WSGI dengan database dari konfigurasi atau DATABASE_URL."""
    url = os.environ.get("DATABASE_URL") or settings["sqlalchemy.url"]
    engine = create_engine(url, pool_pre_ping=True)
    with Configurator(settings=settings) as config:
        config.registry.db_session_factory = sessionmaker(bind=engine)
        config.include(".routes")
        config.scan(".views")
        return config.make_wsgi_app()
