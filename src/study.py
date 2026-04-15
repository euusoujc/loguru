# %%
from loguru import logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from chrome import abrir_chrome
from config_logger import configurar_logger

# %%
chrome = abrir_chrome()
# configurar_logger(caminho_logger=r"C:\Users\julcs\Desktop\Estudos\Pipeline Sabrina\src\log\log.txt")
configurar_logger(caminho=r"C:\Estudos\loguru\src\log",
                  nome="RPA Banco Central", modo="w")
# %%
try:
    logger.info("Abrindo chrome...")
    chrome.get("https://www.youtube.com/watch?v=7uEp74EuZSk")
    chrome.maximize_window()
except Exception as e:
    logger.error(f"Erro ao abrir chrome: {e}")

# %%
