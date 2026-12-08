from importlib import import_module
from os import environ
from os.path import abspath, exists
from sys import path

import pytest

listfunctions = import_module(name="..listfunctions", package="pyaqsapi.listfunctions")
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


def test_counties_by_state(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_counties_by_state(stateFIPS="37", return_header=True).get_status_code() == "200"


def test_aqs_sites_by_county(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_sites_by_county(stateFIPS="15", countycode="001", return_header=True).get_status_code() == "200"


def test_aqs_classes(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_classes(return_header=True).get_status_code() == "200"


def test_aqs_parameters_by_class(setuppyaqsapi):
    assert listfunctions.aqs_parameters_by_class(parameterclass="CRITERIA", return_header=True).get_status_code() == "200"


def test_aqs_mas(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_mas(return_header=True).get_status_code() == "200"


def test_aqs_pqaos(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_pqaos(return_header=True).get_status_code() == "200"


def test_aqs_cbsas(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_cbsas(return_header=True).get_status_code() == "200"


def test_aqs_states(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_states(return_header=True).get_status_code() == "200"


def test_aqs_fields_by_service(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_fields_by_service(service="sampleData", return_header=True).get_status_code() == "200"


def test_aqs_sampledurations(setuppyaqsapi: None) -> None:
    assert listfunctions.aqs_sampledurations(return_header=True).get_status_code() == "200"
