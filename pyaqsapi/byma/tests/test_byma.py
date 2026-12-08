"""pyaqsapi tests for functions imported from the byma submodule."""

from datetime import date
from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path
from warnings import warn

import pytest

byma = import_module(name="..byma", package="pyaqsapi.byma")
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")


@pytest.fixture(autouse=True)
def setuppyaqsapi_byma() -> None:
    if exists("./dev/local.py"):
        # the following should only execute if the file ./dev/local.py exists
        # under the project root folder. This file should not exist on the git
        # repository or in the final package. local loads the AQS user
        # credentials for testing
        path.append(abspath("./dev/"))
        try:
            import local  # type: ignore[import-not-found]  # ty: ignore[import-not-found]
        except ImportError:
            warn(
                "unable to import ./dev/local.py in bycbsa/tests/setupaqsapi \
                 setuppyaqsapi fixture"
            )
        AQSuser, AQSkey = local.setuppyaqsapitest()  # pyrefly: ignore[unbound-name]  # noqa: N806
    else:
        # get the credential information from environment variables if using
        # github actions
        local = None
        AQSuser = environ.get("AQSuser")  # noqa: N806
        assert AQSuser is not None
        AQSkey = environ.get("AQSkey")  # noqa: N806
        assert AQSkey is not None
    helperfunctions.aqs_credentials(username=AQSuser, key=AQSkey)


def test_qa_blanks_byma() -> None:
    assert (
        byma.qa_blanks(
            parameter="88101",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_collocated_assessments_byma() -> None:
    assert (
        byma.qa_collocated_assessments(
            parameter="88101",
            bdate=date(year=2013, month=1, day=1),
            edate=date(year=2013, month=1, day=31),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_one_point_qc_byma() -> None:
    assert (
        byma.qa_one_point_qc(
            parameter="44201",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            MA_code="0660",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateaudit_byma() -> None:
    assert (
        byma.qa_flowrateaudit(
            parameter="88101",
            bdate=date(year=2016, month=1, day=1),
            edate=date(year=2018, month=12, day=31),
            MA_code="0550",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateverification_byma() -> None:
    assert (
        byma.qa_flowrateverification(
            parameter="88101",
            bdate=date(year=2013, month=1, day=1),
            edate=date(year=2013, month=1, day=31),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_pep_audit_byma() -> None:
    assert (
        byma.qa_pep_audit(
            parameter="88101",
            bdate=date(year=2017, month=6, day=1),
            edate=date(year=2017, month=6, day=30),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_transactionsample_byma() -> None:
    assert (
        byma.transactionsample(
            parameter="44201",
            bdate=date(year=2015, month=5, day=15),
            edate=date(year=2015, month=5, day=15),
            MA_code="0972",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualpeferomanceeval_byma() -> None:
    assert (
        byma.qa_annualpeferomanceeval(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualperformanceevaltransaction_byma() -> None:
    assert (
        byma.qa_annualperformanceevaltransaction(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            MA_code="0013",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )
