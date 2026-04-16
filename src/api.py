import requests
from loguru import logger

BASE_URL = "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata"

MOEDAS = {
    "Dólar": "USD",
    "Euro":  "EUR",
}


def buscar_cotacao(moeda: str, data_inicio: str, data_fim: str) -> list[dict]:
    logger.info(f"Consultando {moeda} de {data_inicio} até {data_fim}")

    url = (
        f"{BASE_URL}/CotacaoMoedaPeriodo(moeda=@moeda,dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
        f"?@moeda='{moeda}'&@dataInicial='{data_inicio}'&@dataFinalCotacao='{data_fim}'"
        f"&$format=json&$select=cotacaoCompra,cotacaoVenda,dataHoraCotacao"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        dados = response.json()["value"]
        logger.success(f"{len(dados)} registros obtidos para {moeda}")
        return dados
    except requests.exceptions.Timeout:
        logger.error(f"Timeout ao consultar {moeda}")
    except requests.exceptions.HTTPError as e:
        logger.error(
            f"Erro HTTP {e.response.status_code} ao consultar {moeda}")
    except requests.exceptions.RequestException:
        logger.exception(f"Erro inesperado ao consultar {moeda}")

    return []


def buscar_btc(data_inicio: str, data_fim: str) -> list[dict]:
    logger.info(f"Consultando BTC de {data_inicio} até {data_fim}")

    from datetime import datetime
    fmt = "%m-%d-%Y"
    inicio_ts = int(datetime.strptime(data_inicio, fmt).timestamp())
    fim_ts = int(datetime.strptime(data_fim,    fmt).timestamp())

    url = (
        f"https://api.coingecko.com/api/v3/coins/bitcoin/market_chart/range"
        f"?vs_currency=brl&from={inicio_ts}&to={fim_ts}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        precos = response.json()["prices"]

        dados = [
            {
                "dataHoraCotacao": ts,
                "cotacaoVenda":    preco,
                "cotacaoCompra":   preco,
            }
            for ts, preco in precos
        ]
        logger.success(f"{len(dados)} registros obtidos para BTC")
        return dados
    except requests.exceptions.Timeout:
        logger.error("Timeout ao consultar BTC")
    except requests.exceptions.HTTPError as e:
        logger.error(f"Erro HTTP {e.response.status_code} ao consultar BTC")
    except requests.exceptions.RequestException:
        logger.exception("Erro inesperado ao consultar BTC")

    return []
