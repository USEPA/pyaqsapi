"""pyaqsapi tests for functions imported from the bystate submodule."""

from datetime import date
from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path
from warnings import warn

import pytest

bystate = import_module(name="..bystate", package="pyaqsapi.bysiate")
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")


@pytest.fixture(autouse=True)
def setuppyaqsapi_bystate() -> None:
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
        AQSuser, AQSkey = local.setuppyaqsapitest()  # pyrefly: ignore[unbound-name]
    else:
        # get the credential information from environment variables if using
        # github actions
        local = None
        AQSuser = environ.get("AQSuser")
        assert AQSuser is not None
        AQSkey = environ.get("AQSkey")
        assert AQSkey is not None
    helperfunctions.aqs_credentials(username=AQSuser, key=AQSkey)


def test_monitors(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.monitors(
            parameter="88101",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_sampledata(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.sampledata(
            parameter="45201",
            bdate=date(year=1995, month=5, day=15),
            edate=date(year=1995, month=5, day=15),
            stateFIPS="37",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_annualsummary(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.annualsummary(
            parameter="45201",
            bdate=date(year=1995, month=5, day=15),
            edate=date(year=1999, month=5, day=15),
            stateFIPS="37",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_dailysummary(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.dailysummary(
            parameter="45201",
            bdate=date(year=1995, month=5, day=15),
            edate=date(year=1995, month=5, day=15),
            stateFIPS="37",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_blanks(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_blanks(
            parameter="88101",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_collocated_assessments(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_collocated_assessments(
            parameter="88101",
            bdate=date(year=2013, month=1, day=1),
            edate=date(year=2013, month=1, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateaudit(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_flowrateaudit(
            parameter="88101",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateverification(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_flowrateverification(
            parameter="88101",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2019, month=12, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_one_point_qc(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_one_point_qc(
            parameter="44201",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="25",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_pep_audit(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_pep_audit(
            parameter="88101",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_transactionsample(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.transactionsample(
            parameter="45201",
            bdate=date(year=1995, month=5, day=15),
            edate=date(year=1995, month=5, day=15),
            stateFIPS="37",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualperformanceeval(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_annualperformanceeval(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualperformanceevaltransaction(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.qa_annualperformanceevaltransaction(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_quarterlysummary(setuppyaqsapi_bystate: None) -> None:
    assert (
        bystate.quarterlysummary(
            parameter="88101",
            bdate=date(year=2016, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="37",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )
