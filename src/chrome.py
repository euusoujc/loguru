#%%
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

caminho_driver = r"C:\Users\julcs\Desktop\Estudos\Pipeline Sabrina\src\chrome_driver\chromedriver-win64\chromedriver.exe" # Versão 146

def abrir_chrome():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
 
    service = Service(caminho_driver)
    driver = webdriver.Chrome(service=service, options=options)
    return driver
