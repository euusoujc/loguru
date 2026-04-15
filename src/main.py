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
                  nome="RPA Estudo", modo="w")
# %%
try:
    logger.info("Abrindo chrome...")
    chrome.get("https://www.youtube.com/watch?v=7uEp74EuZSk")
    chrome.maximize_window()
except Exception as e:
    logger.error(f"Erro ao abrir chrome: {e}")

# %%
try:
    logger.info("Iniciando vídeo...")
    play = WebDriverWait(chrome, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.ytp-play-button")))
    play.click()
except Exception as e:
    logger.error(f'Erro ao dar play: {e}')
    chrome.quit()

try:
    logger.info("Colocando em full screen...")
    player = chrome.find_element(By.CSS_SELECTOR, ".html5-video-player")
    ActionChains(chrome).move_to_element(player).perform()

    full = WebDriverWait(chrome, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".ytp-fullscreen-button")))
    full.click()
except Exception as e:
    logger.error(f'Erro: {e}')
    raise

try:
    logger.info("Alterando para maior qualidade...")
    ActionChains(chrome).move_to_element(player).perform()

    settings = WebDriverWait(chrome, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".ytp-settings-button")))
    settings.click()

    # 3 - Clica em Qualidade
    qualidade = WebDriverWait(chrome, 10).until(EC.element_to_be_clickable(
        (By.XPATH, "//div[contains(text(),'Qualidade')]")))
    qualidade.click()

    opcao = WebDriverWait(chrome, 10).until(EC.element_to_be_clickable(
        (By.XPATH, "//span[contains(text(),'1080')]")))
    opcao.click()
except Exception as e:
    logger.error(f'Erro ao selecionar qualidade: {e}')
