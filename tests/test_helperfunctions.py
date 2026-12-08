# pylint: disable=C0114
# pylint: disable=C0115
# pylint: disable=C0116
# pylint: disable=E0401

from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path

import pytest
from pandas import DataFrame

metadatafunctions = import_module(name="..metadatafunctions", package="pyaqsapi.metadatafunctions")
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")
aqs_credentials = getattr(helperfunctions, "aqs_credentials")


@pytest.fixture(autouse=True)
def setuppyaqsapi() -> None:  # pylint: disable=W0613
    if exists("./dev/local.py"):
        # the following should only execute if the file ./dev/local.py exists
        # under the project root folder. This file should not exist on the git
        # repository or in the final package. local loads the AQS user
        # credentials for testing
        path.append(abspath("./dev"))
        import local  # type: ignore[import-not-found]  # ty: ignore[import-not-found]  # pylint: disable=C0415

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
def test_aqs_removeheader(setuppyaqsapi: None) -> None:  # pylint: disable=W0613
    returnvalue = metadatafunctions.aqs_knownissues(return_header=False)
    assert isinstance(returnvalue, DataFrame)
