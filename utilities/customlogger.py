import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        # Create logs folder if not exists
        logs_path = os.path.abspath(os.curdir) + '\\logs'
        if not os.path.exists(logs_path):
            os.makedirs(logs_path)

        path = logs_path + '\\automation.log'

        logger = logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)

        file_handler = logging.FileHandler(path)
        file_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            '%(asctime)s: %(levelname)s: %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p')
        file_handler.setFormatter(formatter)

        if not logger.handlers:
            logger.addHandler(file_handler)

        return logger






