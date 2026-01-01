import traceback

from loginPage import driver,Login
import pytest

def test_login():
    try:
        L1 = Login(driver)
        L1.selectState()
        L1.selectCity()
        L1.submitDetails()
    except:
        traceback.print_exc()