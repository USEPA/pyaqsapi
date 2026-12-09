"""nox configuration file."""

import os
import re
from importlib.metadata import PackageNotFoundError, version

import nox

# Force Conda to use the rattler solver for all subprocesses (including conda create)
os.environ["CONDA_SOLVER"] = "rattler"

nox.options.default_venv_backend = "conda"
nox.options.reuse_existing_virtualenvs = True
python_default_version = "3.14"
python_supported_versions = ["3.11", "3.12", "3.13", "3.15"]


def ensure_conda_version(conda_min_version: tuple[int, ...] = (26, 10, 1)) -> None:
    """Verify the Conda package meets the minimum version requirement."""
    try:
        conda_version = version("conda")
    except PackageNotFoundError as exc:
        raise RuntimeError("Conda is not installed in the Python environment running Nox.") from exc

    match = re.search(r"(\d+\.\d+\.\d+)", conda_version)
    if not match:
        raise RuntimeError(f"Could not parse Conda version from: {conda_version!r}")

    current = tuple(int(part) for part in match.group(1).split("."))
    if current < conda_min_version:
        min_str = ".".join(map(str, conda_min_version))
        raise RuntimeError(
            f"Conda >= {min_str} is required for conda-pypi, found {match.group(1)}. Run `conda self update` to upgrade."
        )


def delete_stubs() -> None:
    """Recursively delete all .pyi stub files in the project directory."""
    proj_dir: str = os.path.dirname(__file__)
    exclude_dirs: set[str] = {".nox", ".git"}
    count = 0
    for root, dirs, files in os.walk(proj_dir):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            if file.endswith(".pyi"):
                count += 1
                cfile = os.path.join(root, file)
                print(f"Deleted {cfile}")
                os.remove(path=cfile)
    print(f"Deleted {count} stub files")


@nox.session(default=True, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def pyclean(session: nox.Session) -> None:
    """Run pyclean to remove old build artifacts."""
    session.conda_install("--strict-channel-priority", "pyclean", "nox", channel=["conda-forge"])
    session.run("pyclean", ".", "--debris", "all")
    session.run("python", "-c", "import noxfile; noxfile.delete_stubs()")


@nox.session(
    default=True,
    python=python_default_version,
    venv_backend="conda",
    requires=["condainstall"],
    venv_params=["--solver=rattler"],
)
def tests(session: nox.Session) -> None:
    """Run unit tests with pytest."""
    session.conda_install(
        "--strict-channel-priority",
        "certifi",
        "cryptography",
        "keyring",
        "pandas",
        "pytest",
        "ratelimit",
        "requests",
        "ruff",
        "pylint",
        "pytest-cov",
        "pytest-ruff",
        "pytest-sugar",
        "pytest-rerunfailures",
        "pytest-pylint",
        channel=["conda-forge", "conda-pypi"],
    )
    # required to install the local conda package in this session before running pytest,
    # otherwise pytest will not find the pyaqsapi package and its modules
    session.run("conda", "install", "--use-local", r"dist\noarch\pyaqsapi-1.0.2-py_0.conda")
    session.run("pytest")


@nox.session(
    default=False,
    python=python_supported_versions,
    venv_backend="conda",
    requires=["pyclean", "format", "condainstall"],
    venv_params=["--solver=rattler"],
)
def test_versions(session: nox.Session) -> None:
    """
    Run unit tests across supported python versions with pytest.

    (note: this will take a long time)
    """
    session.conda_install(
        "--strict-channel-priority",
        "pytest",
        "ruff",
        "pylint",
        "pytest-cov",
        "pytest-ruff",
        "pytest-sugar",
        "pytest-rerunfailures",
        "pytest-pylint",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("pytest")


@nox.session(default=True, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def format(session: nox.Session) -> None:
    """Format code using ruff."""
    session.conda_install("--strict-channel-priority", "ruff", channel=["conda-forge", "conda-pypi"])
    session.run("ruff", "format", ".", "--check", "--diff")


@nox.session(default=True, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def lint_ruff(session: nox.Session) -> None:
    """Lint code using ruff."""
    session.conda_install("--strict-channel-priority", "ruff", channel=["conda-forge"])
    session.run("ruff", "check", "--diff", ".")


@nox.session(
    default=True,
    python=python_default_version,
    venv_backend="conda",
    requires=["lint_ruff"],
    venv_params=["--solver=rattler"],
)
def lint(session: nox.Session) -> None:
    """Lint pyaqsapi code."""
    pass


@nox.session(default=True, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def docs(session: nox.Session) -> None:
    """Build pyaqsapi's documentation using sphinx."""
    session.conda_install(
        "--strict-channel-priority",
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


@nox.session(default=False, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def typecheck_ty(session: nox.Session) -> None:
    """Typecheck the pyaqsapi project using ty."""
    session.conda_install(
        "--strict-channel-priority",
        "certifi",
        "nox",
        "pandas",
        "pytest",
        "sphinx",
        "sphinxcontrib-bibtex",
        "ty",
        "types-ratelimit",
        "types-requests",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("ty", "check")


@nox.session(default=False, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def typecheck_pyrefly(session: nox.Session) -> None:
    """Typecheck the pyaqsapi project using pyrefly."""
    session.conda_install(
        "--strict-channel-priority",
        "certifi",
        "nox",
        "pandas-stubs",
        "pyrefly",
        "pytest",
        "types-ratelimit",
        "types-requests",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("pyrefly", "check")


@nox.session(default=False, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def typecheck_mypy(session: nox.Session) -> None:
    """Typecheck the pyaqsapi project using mypy."""
    session.conda_install(
        "--strict-channel-priority",
        "mypy",
        "nox",
        "pandas-stubs",
        "types-requests",
        "types-ratelimit",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("mypy")


@nox.session(default=False, python=python_default_version, venv_backend="conda", venv_params=["--solver=rattler"])
def typecheck_pyright(session: nox.Session) -> None:
    """Typecheck the pyaqsapi project using pyright."""
    session.conda_install(
        "--strict-channel-priority",
        "pyright",
        "nox",
        "pandas-stubs",
        "types-requests",
        "types-ratelimit",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("pyright", ".")


@nox.session(
    default=False,
    python=python_default_version,
    venv_backend="conda",
    venv_params=["--solver=rattler"],
)
def typecheck(session: nox.Session) -> None:  # pylint: disable=W0613
    """Typecheck the pyaqsapi project using the typecheckers listed in requires (Currently `ty` and `pyrefly`)."""
    pass  # pylint: disable=W0107


@nox.session(default=True, python=python_default_version, venv_backend="none", venv_params=["--solver=rattler"])
def condabuild(session: nox.Session) -> None:
    """Build pyaqsapi with conda-build in the active Conda environment."""
    session.run("conda-build", "recipe", "--output-folder", "dist", "--no-anaconda-upload")


@nox.session(
    default=True,
    python=python_default_version,
    venv_backend="conda",
    requires=["condabuild", "docs"],
    venv_params=["--solver=rattler"],
)
def condainstall(session: nox.Session) -> None:
    """Install the local conda pyaqsapi package using conda."""
    session.run("conda", "install", "--use-local", r"dist\noarch\pyaqsapi-1.0.2-py_0.conda")


@nox.session(
    default=True,
    python=python_default_version,
    venv_backend="conda",
    requires=["typecheck", "condainstall"],
    venv_params=["--solver=rattler"],
)
def stubgen(session: nox.Session) -> None:
    """Generate pyaqsapi stub files using mypy."""
    session.conda_install(
        "--strict-channel-priority",
        "certifi",
        "cryptography",
        "mypy",
        "nox",
        "pandas",
        "pandas-stubs",
        "pyright",
        "ratelimit",
        "sphinx",
        "types-requests",
        "types-ratelimit",
        channel=["conda-forge", "conda-pypi"],
    )
    session.run("conda", "install", "--use-local", r"dist\noarch\pyaqsapi-1.0.2-py_0.conda")
    session.run("stubgen", "-p", "pyaqsapi", "--include-docstrings", "--include-private", "-o", ".")
    session.run("python", "dontlintpyifiles.py")
