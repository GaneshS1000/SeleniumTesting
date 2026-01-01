from SeleniumTesting import gmail
from gmail import driver,Gmail
import pytest
from pytest_csv_params.decorator import csv_params

@csv_params(
    data_file="C:\Users\Ganesh S\PycharmProjects\Testing\csvfiles\gmail.csv",
    id_col="ID",
    data_casts={
        "Email":str,
        "Password":str
    }
)
def test_Email(Email:str,Password:str):
    G1 = Gmail(driver)
    G1.enterEmail(Email)
    G1.enterPassword(Password)
    G1.selectCompose()
    G1.composeMail(Email)



