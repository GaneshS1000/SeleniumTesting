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
@pytest.mark.xfail
@csv_params(
    data_file= r"C:\Users\Ganesh S\PycharmProjects\Testing\csvfiles\participants.csv",
    id_col="ID",
    data_casts={
        "Name":str,
        "Designation":str,
        "Organization":str
    }
)
def test_MockExam(Name:str,Designation:str,Organization:str):
    with pytest.raises(AssertionError):
        driver.get("https://mockexam1cpsat.agiletestingalliance.org/")
        M1 = MockExam(driver)
        M1.clickOnCloseBtn()
        M1.clickOnPrimaryMenu()
        M1.clickOnListOfParticipants()
        M1.scrollDownToListOfParticipants()
        M1.enterTheParticipantName(Name)
        M1.searchForTheParticipant()
        retrievedParticipantDetails = M1.getParticipantDetails()
    assert compareParticipantDetails(Name,Designation,Organization,retrievedParticipantDetails)

