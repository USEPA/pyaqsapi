# pylint: disable=C0114
# pylint: disable=C0115
# pylint: disable=C0116
# pylint: disable=E0401

from os import environ
from os.path import abspath, exists
from sys import path

import pytest
from pandas import DataFrame

from pyaqsapi import metadatafunctions
from pyaqsapi.helperfunctions import aqs_credentials


@pytest.fixture
def setuppyaqsapi(autouse=True):  # pylint: disable=W0613
    if exists("./dev/local.py"):
        # the following should only execute if the file ./dev/local.py exists
        # under the project root folder. This file should not exist on the git
        # repository or in the final package. local loads the AQS user
        # credentials for testing
        path.append(abspath("./dev"))
        import local  # type: ignore[import-not-found]  # pylint: disable=C0415

        AQSuser, AQSkey = local.setuppyaqsapitest()
        aqs_credentials(username=AQSuser, key=AQSkey)
    else:
        # get the credential information from environment variables if using
        # github actions
        AQSuser = environ.get("AQSuser")
        assert AQSuser is not None
        AQSkey = environ.get("AQSkey")
        assert AQSkey is not None
        aqs_credentials(username=AQSuser, key=AQSkey)


# none of the other test functions use aqsremove_header, so we create a unit
# test to make sure that
def test_aqs_removeheader(setuppyaqsapi):  # pylint: disable=W0613
    returnvalue = metadatafunctions.aqs_knownissues(return_header=False)
    assert isinstance(returnvalue, DataFrame)


class _FakeResponse:  # a requests.Response stand-in for _setall
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def json(self):
        return self._payload


def test_setall_header_without_rows():
    """A header without "rows", as isAvailable sends (issue #76), does not raise.

    Runs without credentials or network access.
    """
    from pyaqsapi.helperfunctions import AQSAPI_V2

    result = AQSAPI_V2()
    result._setall(
        _FakeResponse({
            "Header": [
                {
                    "status": "API service is up and running healthy.",
                    "request_time": "2026-12-04T22:19:12-05:00",
                    "url": "http://aqs.epa.gov/api/metaData/isAvailable",
                }
            ],
            "Data": [],
        })
    )
    assert result.get_status_code() == "200"
    assert result.get_status() == "API service is up and running healthy."
    assert result.get_numberofrows() == 0


def test_setall_header_with_rows():
    """A header with "rows" still sets the row count from the header."""
    from pyaqsapi.helperfunctions import AQSAPI_V2

    result = AQSAPI_V2()
    result._setall(
        _FakeResponse({
            "Header": [
                {
                    "status": "Success",
                    "request_time": "2026-12-04T22:19:12-05:00",
                    "url": "http://aqs.epa.gov/api/list/states",
                    "rows": 2,
                }
            ],
            "Data": [{"code": "01"}, {"code": "02"}],
        })
    )
    assert result.get_numberofrows() == 2
