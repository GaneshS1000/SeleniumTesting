import traceback
from matchingParticipants import driver,Participants
import pytest

@pytest.fixture
def participantDet():
    return {"Name":"Siddharth Polke",
                       "Designation":"Software Test Team Lead",
                        "Organization":"Amdocs"}
def test_Participants(participantDet):
    try:
        P1 = Participants(driver)
        P1.clickOnCloseBtn()
        P1.clickOnHamburgerMenu()
        P1.clickOnParticipantMenu()
        P1.scrollDownToParticipants()
        P1.enterTheParticipantName(participantDet["Name"])
        P1.getParticipantDetails()
    except:
        traceback.print_exc()

