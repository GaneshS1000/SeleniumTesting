import traceback

from Paragraph import driver,Paragraph
import pytest


def test_Paragraph():
    try:
        P1 = Paragraph(driver)
        P1.clickOnCloseBtn()
        P1.clickOnHamburgerMenu()
        P1.selectChallenge1()
        P1.clickOnSecondCloseBtn()
        P1.scrollToPara()
        P1.para1()
        P1.para2()
        P1.para3()
        P1.para4()
        P1.para5()
        P1.scrollToTop()
        P1.navigateToChallenge2()
        P1.scrollToBottom()
        P1.fetchNamesofSpeakers()
        P1.scrollToTop()
        P1.navigateToChallenge4()
        P1.scrollToBottom()
        P1.captureTweet()
    except:
        traceback.print_exc()
