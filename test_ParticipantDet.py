import traceback

from agiletesting import driver,MockExam
import pytest
from pytest_csv_params.decorator import csv_params

def compareParticipantDetails(Name:str,Designation:str,Organization:str,retrievedParticipantDetails):
    flag = True
    if retrievedParticipantDetails["ParticipantName"]!=Name:
        flag = False
    if retrievedParticipantDetails["ParticipantDesignation"]!=Designation:
        flag = False
    if retrievedParticipantDetails["ParticipantCompany"]!=Organization:
        flag = False
    return flag

def navigateToHome():
    driver.navigate().to("https://mockexam1cpsat.agiletestingalliance.org/")

@pytest.fixture(params=[{"Name":"Siddharth Polke",
                       "Designation":"Software Test Team Lead",
                        "Organization":"Amdocs"},{"Name":"Hemant Mane",
                       "Designation":"Scrum Master",
                        "Organization":"Capgemini"}])
def participantDet(request):
    print("No Major Prestep for this test")
    yield request.param
    print("No post step for this testcase")

pytest.fixture(scope="session")
def test_MockExam(participantDet):
    try:
        driver.get("https://mockexam1cpsat.agiletestingalliance.org/")
        M1 = MockExam(driver)
        M1.clickOnCloseBtn()
        M1.clickOnPrimaryMenu()
        M1.clickOnListOfParticipants()
        M1.scrollDownToListOfParticipants()
        M1.enterTheParticipantName(participantDet["Name"])
        M1.searchForTheParticipant()
        retrievedParticipantDetails = M1.getParticipantDetails()
        assert compareParticipantDetails(participantDet["Name"],participantDet["Designation"],participantDet["Organization"],retrievedParticipantDetails)
    except AssertionError:
        pytest.fail("Assertion Error")
    except:
        traceback.print_exc()
        pytest.fail("Unknown Exception", pytrace=False)