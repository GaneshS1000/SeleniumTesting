import traceback

from searchYear import driver,Candidates
import pytest

@pytest.mark.parametrize("test_input,test_output",[("1987",['City', '1', '1987', '4000+']),("1988",['City', '1', '1987', '4000+'])])
def test_SearchYear(test_input,test_output):
    try:
        C1 = Candidates(driver)
        C1.clickOnCloseBtn()
        C1.clickOnAboutLink()
        C1.scrollToBottom()
        C1.enterNumber(test_input)
        C1.clickOnSearchBtn()
        assert C1.printCandidates() == test_output
        C1.navigateToHome()
    except:
        traceback.print_exc()
        pytest.fail("Assertion Error")