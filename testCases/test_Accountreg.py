from pageObect.AccountregPage import AccountRegisterPage
from pageObect.HomePage import HomePage
from utilities import randomstring
import os

from utilities.customlogger import LogGen
from utilities.readproperties import ReadConfig


class TestAccountreg:
    baseUrl=ReadConfig().getApplicationUrl()
    logger=LogGen.loggen()


    def test_accountreg(self,setup):
        self.logger.info("**** test_001_AccountRegistration started *** ")
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.logger.info("Launching Application")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.hp=HomePage(self.driver)
        self.hp.my_account_page()
        self.logger.info("Clicking on My Account Page ")
        self.hp.register_page()
        self.logger.info("Proving customer details for registration")

        self.acp=AccountRegisterPage(self.driver)
        self.acp.setfirstname("sair")
        self.acp.setlastname("saie")
        self.email=randomstring.random_string_generator()+'@gmail.com'
        self.acp.setemailid(self.email)
        self.acp.settelephone("75165188")
        self.acp.setpassword("sadef")
        self.acp.setconfirmpassword("sadef")
        self.acp.setprivacypolicy()
        self.acp.clickbtn()
        self.conf=self.acp.getconfirmmsg()


        if self.conf=="Your Account Has Been Created!":
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots\\" + "test_accountreg.png")
            assert False
        self.logger.info("**** test_001_AccountRegistration finished *** ")

        self.driver.quit()
        self.logger.info("**** test_002_AccountRegistration finished *** ")





