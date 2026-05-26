from selenium.webdriver.common.by import By


class AccountRegisterPage:
    textbox_firstname_name="firstname"
    textbox_lastname_name="lastname"
    textbox_email_id="input-email"
    textbox_telephone_name="telephone"
    textbox_password_name="password"
    textbox_confirm_password="confirm"
    checkbox_policy_name="agree"
    btn_cnt_xpath="//input[@value='Continue']"
    text_msgconf_xpath="//h1[normalize-space()='Your Account Has Been Created!']"



    def __init__(self,driver):
        self.driver=driver

    def setfirstname(self,fname):
        self.driver.find_element(By.NAME,self.textbox_firstname_name).send_keys(fname)
    def setlastname(self,lname):
        self.driver.find_element(By.NAME,self.textbox_lastname_name).send_keys(lname)
    def setemailid(self,email):
        self.driver.find_element(By.ID,self.textbox_email_id).send_keys(email)
    def settelephone(self,phone):
        self.driver.find_element(By.NAME,self.textbox_telephone_name).send_keys(phone)
    def setpassword(self,pwd):
        self.driver.find_element(By.NAME,self.textbox_password_name).send_keys(pwd)
    def setconfirmpassword(self,cnfpwd):
        self.driver.find_element(By.NAME,self.textbox_confirm_password).send_keys(cnfpwd)
    def setprivacypolicy(self):
        self.driver.find_element(By.NAME,self.checkbox_policy_name).click()
    def clickbtn(self):
        self.driver.find_element(By.XPATH,self.btn_cnt_xpath).click()
    def getconfirmmsg(self):
        try:
          return self.driver.find_element(By.XPATH,self.text_msgconf_xpath).text
        except:
            None
