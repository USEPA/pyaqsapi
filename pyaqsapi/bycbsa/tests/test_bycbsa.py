"""pyaqsapi tests for functions imported from the bycbsa submodule."""

from datetime import date
from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path
from warnings import warn

import pytest

# import pyaqsapi.bycbsa as bycbsa
bycbsa = import_module(name="..bycbsa", package="pyaqsapi.bycbsa")
# from pyaqsapi.helperfunctions import aqs_credentials
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")


@pytest.fixture(autouse=True)
def setuppyaqsapi_bycbsa() -> None:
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


def test_monitors_bycbsa() -> None:
    assert (
        bycbsa.monitors(
            parameter="42602",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=1, day=1),
            cbsa_code="16740",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_annualsummary_bycbsa() -> None:
    assert (
        bycbsa.annualsummary(
            parameter="42602",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=1, day=1),
            cbsa_code="16740",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_dailysummary_bycbsa() -> None:
    assert (
        bycbsa.dailysummary(
            parameter="42602",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=1, day=1),
            cbsa_code="16740",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_sampledata_bycbsa() -> None:
    assert (
        bycbsa.sampledata(
            parameter="42602",
            bdate=date(year=2015, month=1, day=1),
            edate=date(year=2017, month=1, day=1),
            cbsa_code="16740",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )


def test_quarterlysummary_bycbsa() -> None:
    assert (
        bycbsa.quarterlysummary(
            parameter="42602",
            bdate=date(year=2017, month=1, day=1),
            edate=date(year=2017, month=12, day=31),
            cbsa_code="16740",
            return_header=True,
        )[0].get_status_code()
        == "200"
    )
