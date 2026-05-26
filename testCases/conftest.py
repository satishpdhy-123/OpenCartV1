from datetime import datetime

import pytest
from selenium import webdriver
import os



@pytest.fixture
def setup(browser):
    if browser == "firefox":
        driver= webdriver.Firefox()
        print("Launching firefox browser.........")
    elif browser == "edge":
        driver= webdriver.Edge()
        print("Launching edge browser.........")
    else:
        driver= webdriver.Chrome()
        print("Launching chrome browser.........")
    return driver

def pytest_addoption(parser):
    parser.addoption("--browser")
@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")


def pytest_configure(config):
    config.metadata['Project Name']='opencart'
    config.metadata['Project Version']='1.0'
    config.metadata['Module Name']='custregistration'
    config.metadata['Project Author']='satish'
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME",None)
    metadata.pop("Plugins",None)
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
   config.option.htmlpath = os.path.abspath(os.curdir)+"\\reports\\"+datetime.now().strftime("%d-%m-%Y %H-%M-%S")+".html"




