"""pyaqsapi tests for functions imported from the bysite submodule."""

from datetime import date
from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path
from warnings import warn

import pytest

bysite = import_module(name="..bysite", package="pyaqsapi.bysite")
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")


@pytest.fixture(autouse=True)
def setuppyaqsapi_bysite() -> None:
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


def test_sampledata(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.sampledata(
            parameter="44201",
            bdate=date(year=2017, month=6, day=18),
            edate=date(year=2017, month=6, day=18),
            stateFIPS="37",
            countycode="183",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_annualsummary(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.annualsummary(
            parameter="44201",
            bdate=date(year=2017, month=6, day=18),
            edate=date(year=2017, month=6, day=18),
            stateFIPS="37",
            countycode="183",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_dailysummary(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.dailysummary(
            parameter="44201",
            bdate=date(year=2017, month=6, day=18),
            edate=date(year=2017, month=6, day=18),
            stateFIPS="37",
            countycode="183",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_blanks(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_blanks(
            parameter="44201",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="01",
            countycode="033",
            sitenum="1002",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_monitors(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.monitors(
            parameter="42401",
            bdate=date(year=2015, month=5, day=1),
            edate=date(year=2019, month=5, day=2),
            stateFIPS="15",
            countycode="001",
            sitenum="0007",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_collocated_assessments(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_collocated_assessments(
            parameter="88101",
            bdate=date(year=2013, month=1, day=1),
            edate=date(year=2013, month=1, day=31),
            stateFIPS="01",
            countycode="089",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateaudit(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_flowrateaudit(
            parameter="88101",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="01",
            countycode="073",
            sitenum="2003",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_one_point_qc(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_one_point_qc(
            parameter="44201",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="25",
            countycode="001",
            sitenum="0002",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_flowrateverification(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_flowrateverification(
            parameter="88101",
            bdate=date(year=2018, month=1, day=1),
            edate=date(year=2018, month=1, day=31),
            stateFIPS="25",
            countycode="001",
            sitenum="0002",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_transactionsample(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.transactionsample(
            parameter="44201",
            bdate=date(year=2017, month=6, day=18),
            edate=date(year=2017, month=6, day=18),
            stateFIPS="37",
            countycode="183",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualpeferomanceeval(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_annualpeferomanceeval(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            countycode="003",
            sitenum="0010",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_quarterlysummary(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.quarterlysummary(
            parameter="88101",
            bdate=date(year=2016, month=1, day=1),
            edate=date(year=2016, month=1, day=31),
            stateFIPS="37",
            countycode="183",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_pep_audit(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_pep_audit(
            parameter="88101",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2019, month=12, day=31),
            stateFIPS="01",
            countycode="089",
            sitenum="0014",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_qa_annualperformanceevaltransaction(setuppyaqsapi_bysite: None) -> None:
    assert (
        bysite.qa_annualperformanceevaltransaction(
            parameter="44201",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            stateFIPS="01",
            countycode="003",
            sitenum="0010",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )
