"""nox configuration file."""

import nox

# from pathlib import Path


nox.options.default_venv_backend = "conda"
nox.options.reuse_existing_virtualenvs = True
python_default_version = "3.14"
python_supported_versions = ["3.11", "3.12", "3.13", "3.15"]


@nox.session(python=python_default_version, venv_backend="conda", requires=["pyclean", "format", "stubgen", "condainstall"])
def tests(session):
    """Run unit tests with pytest."""
    session.conda_install(
        "pytest",
        "pytest-cov",
        "pytest-ruff",
        "pytest-sugar",
        "pytest-rerunfailures",
        "pytest-pylint",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("pytest")


@nox.session(python=python_default_version, venv_backend="conda")
def format(session):
    """Format code using ruff."""
    session.conda_install("ruff", channel=["conda-forge", "conda-pypi"])
    session.run("ruff", "format", ".", "--check", "--diff")


@nox.session(python=python_default_version, venv_backend="conda")
def pyclean(session):
    """Run pyclean to remove old build artifacts."""
    session.conda_install("pyclean", channel=["conda-forge"])
    session.run("pyclean", ".", "--debris", "all")


@nox.session(python=python_default_version, venv_backend="conda")
def docs(session):
    """Build pyaqsapi's documentation using sphinx."""
    session.conda_install(
        "pandas",
        "sphinx",
        "ratelimit",
        "sphinxcontrib-apidoc",
        "sphinx-rtd-theme",
        "sphinxcontrib-bibtex",
        "numpydoc",
        channel=["conda-forge"],
    )
    session.chdir("docs")
    session.run("python", "-m", "sphinx", "-M", "clean", ".", "_build", "--jobs", "auto")
    session.run("sphinx-build", "-M", "html", ".", "_build", "--jobs", "auto")
    session.run("sphinx-build", "-M", "html", ".", "_build", "--jobs", "auto")


@nox.session(python=python_default_version, venv_backend="conda")
def typecheck(session):
    """Typecheck the pyaqsapi project using mypy."""
    session.conda_install("mypy", "pandas-stubs", "types-requests", "types-ratelimit", channel=["conda-forge", "conda-pypi"])
    session.run("mypy", "-p", "pyaqsapi")


@nox.session(python=python_default_version, venv_backend="none")
def condabuild(session):
    """Build pyaqsapi with conda-build in the active Conda environment."""
    session.run("conda-build", "recipe", "--output-folder", "dist", "--no-anaconda-upload")


@nox.session(python=python_default_version, venv_backend="conda", requires=["typecheck"])
def stubgen(session):
    """ "Generate pyaqsapi stub files using mypy."""
    session.conda_install("mypy", channel="conda-forge")
    session.run("stubgen", "-p", "pyaqsapi", "--include-docstrings", "--include-private", "-o", ".")
    session.run("python", "dontlintpyifiles.py")


@nox.session(python=python_default_version, venv_backend="conda", requires=["condabuild", "docs", "stubgen"])
def condainstall(session):
    """Install the conda pyaqsapi using conda."""
    # session.conda_install(['conda-build', 'setuptools>=77.0.3'], channel=['conda-forge'])
    session.run("conda", "install", "--use-local", r"dist\noarch\pyaqsapi-1.0.2-py_0.conda")
