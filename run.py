import os

import pytest
if __name__ == '__main__':
    pytest.main(['./case','-s','--alluredir=allure-results','--clean-alluredir'])
    os.system('allure generate allure-results -o allure-report --clean')