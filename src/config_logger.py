#%%
from loguru import logger

def configurar_logger(caminho_logger):
    logger.add(caminho_logger, 
           format="{time:DD:HH:mm} | {level.icon} | {level:<8} |{message}",
           encoding="utf-8",
           colorize=True,
           mode="w",
           retention="5 days",
           backtrace=True,
           diagnose=True)