import os
import time

from pageObect.HomePage import HomePage
from pageObect.LoginPage import LoginPage
from pageObect.LogoutPage import MyAccountPage
from utilities import XLUtils
from utilities.customlogger import LogGen
from utilities.readproperties import ReadConfig


class TestloginDdt:
    basicUrl=ReadConfig.getApplicationUrl()
    logger=LogGen.loggen()
    path=os.path.abspath(os.curdir)+"\\testData\\OpencartProject_LoginData.xlsx"

    def test_loginDdt(self,setup):
        self.logger.info("******* test_loginDdt *******")
        self.row=XLUtils.getRowCount(self.path,'Sheet1')
        lst_status=[]
        self.driver=setup
        self.driver.get(self.basicUrl)
        self.driver.maximize_window()


        self.hp=HomePage(self.driver)
        self.lp=LoginPage(self.driver)
        self.acp=MyAccountPage(self.driver)
        for r in range(2,self.row+1):
            self.hp.my_account_page()
            self.hp.login_page()

            self.email=XLUtils.readData(self.path,"Sheet1",r,1)
            self.passwd=XLUtils.readData(self.path,"Sheet1",r,2)
            self.exp=XLUtils.readData(self.path,"Sheet1",r,3)


            self.lp.setemail(self.email)
            self.lp.setpassword(self.passwd)
            self.lp.ClickLogin()
            time.sleep(5)
            self.logger.info("******* test_loginDdt *******")
            self.targetpage=self.lp.ismyaccountpageexist()

            if self.exp=='Valid':
              if self.targetpage==True:
                  lst_status.append('Pass')
                  self.hp.my_account_page()
                  self.acp.Logout()
              else:
                  lst_status.append('Fail')
            elif self.exp=='Invalid':
                if self.targetpage == True:
                    lst_status.append('Fail')
                    self.hp.my_account_page()
                    self.acp.Logout()
                else:
                    lst_status.append('Pass')
        self.driver.close()
        if "Fail" not in lst_status:
            assert True
        else:
            assert False
        self.logger.info("******* test_loginDdt End *******")




