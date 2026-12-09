from setuptools import find_packages, setup

setup(
    name="paw-products-api-adelia",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pyramid>=2.0,<3",
        "waitress>=3,<4",
        "pyramid_tm>=2,<3",
        "pyramid_retry>=2,<3",
        "SQLAlchemy>=2,<3",
        "alembic>=1.13,<2",
        "psycopg2-binary>=2.9,<3",
        "marshmallow>=3.19,<4",
        "python-dotenv>=1,<2",
        "zope.sqlalchemy>=3,<5",
        "transaction>=4,<6",
    ],
    extras_require={"testing": ["pytest>=8,<10", "WebTest>=3,<4"]},
    entry_points={"paste.app_factory": ["main = products_api:main"]},
)
