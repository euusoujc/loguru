import sys
from loguru import logger
from datetime import datetime


def configurar_logger(caminho: str, nome: str, modo: str = "w") -> None:
    logger.remove()

    data_hoje = datetime.now().strftime("%d-%m-%Y")
    arquivo = f"{caminho}/{nome}_{data_hoje}.log"

    logger.add(
        sink=arquivo,
        format="{time:DD/MM/YYYY HH:mm:ss} | {level.icon} | {level:<8} | {message}",
        encoding="utf-8",
        colorize=False,
        mode=modo,
        retention="5 days",
        backtrace=True,
        diagnose=True,
    )

    logger.add(
        sys.stderr,
        format="{time:DD/MM/YYYY HH:mm:ss} | {level.icon} | <level>{level:<8}</level> | {message}",
        colorize=True,
    )