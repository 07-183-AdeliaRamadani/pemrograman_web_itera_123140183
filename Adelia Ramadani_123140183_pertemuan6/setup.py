from setuptools import find_packages, setup

setup(
    name="pyramid-mahasiswa-paw",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "pyramid>=2.0,<3", "waitress>=3,<4", "SQLAlchemy>=2,<3",
        "alembic>=1.13,<2", "psycopg2-binary>=2.9,<3",
    ],
    extras_require={"testing": ["WebTest>=3,<4"]},
    entry_points={"paste.app_factory": ["main = pyramid_mahasiswa:main"]},
)
