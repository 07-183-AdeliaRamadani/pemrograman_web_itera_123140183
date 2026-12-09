import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from webtest import TestApp

from products_api import main
from products_api.models.meta import Base


@pytest.fixture
def app():
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    test_app = TestApp(main({}, dbengine=engine))
    yield test_app
    Base.metadata.drop_all(engine)
    engine.dispose()
