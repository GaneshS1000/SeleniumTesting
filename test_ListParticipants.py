import traceback
from ListParticipants import driver,Participants
import pytest
from pytest_csv_params.decorator import csv_params

@pytest.fixture
def partName():
    return "Ka"

def test_Participants(partName):
    try:
        P1 = Participants(driver)
        P1.clickOnCloseBtn()
        P1.clickOnPrimaryMenu()
        P1.clickOnListOfParticipants()
        P1.scrollDownToParticipants()
        P1.enterTheParticipantName(partName)
        P1.searchForParticipant()
        P1.getParticipantDetails()
    except:
        traceback.print_exc()
        pytest.fail("Unknown Exception", pytrace=False)