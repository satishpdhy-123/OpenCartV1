import configparser
import  os

config = configparser.RawConfigParser()
config_path=(os.path.abspath(os.curdir)+'\\configuration\\confing.ini')
config.read(config_path)

class ReadConfig:
    @staticmethod
    def getApplicationUrl():
        url=config.get('commonInfo','baseUrl')
        return url
    @staticmethod
    def getUserEmail():
        username=config.get('commonInfo','email')
        return username
    @staticmethod
    def getPassword():
        pwd=config.get('commonInfo','password')
        return pwd


