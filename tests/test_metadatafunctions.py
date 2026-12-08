# pylint: disable=C0114
# pylint: disable=C0115
# pylint: disable=C0116
# pylint: disable=E0401


from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path

import pytest

metadatafunctions = import_module(name="..metadatafunctions", package="pyaqsapi.metadatafunctions")
helperfunctions = import_module(name="..helperfunctions", package="pyaqsapi.helperfunctions")
aqs_credentials = getattr(helperfunctions, "aqs_credentials")


@pytest.fixture(autouse=True)
def setuppyaqsapi() -> None:
    if exists("./dev/local.py"):
        # the following should only execute if the file ./dev/local.py exists
        # under the project root folder. This file should not exist on the git
        # repository or in the final package. local loads the AQS user
        # credentials for testing
        path.append(abspath("./dev"))
        import local  # type: ignore[import-not-found]  # ty: ignore[import-not-found]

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


def test_aqs_knownissues() -> None:
    assert metadatafunctions.aqs_knownissues(return_header=True).get_status_code() == "200"


def test_aqs_revisionhistory() -> None:
    assert metadatafunctions.aqs_revisionhistory(return_header=True).get_status_code() == "200"
