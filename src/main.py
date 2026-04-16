from config_logger import configurar_logger
from api import buscar_cotacao, buscar_btc, MOEDAS
from relatorio import preparar_dataframe, preparar_comparativo, calcular_resumo
from loguru import logger
from datetime import date, timedelta


def main():
    configurar_logger(caminho="logs", nome="cotacoes")
    logger.info("Aplicação iniciada")

    data_fim = date.today()
    data_inicio = data_fim - timedelta(days=30)

    di = data_inicio.strftime("%m-%d-%Y")
    df_ = data_fim.strftime("%m-%d-%Y")

    dataframes = {}

    for nome, codigo in MOEDAS.items():
        dados = buscar_cotacao(codigo, di, df_)
        if dados:
            dataframes[nome] = preparar_dataframe(dados, fonte="bcb")

    dados_btc = buscar_btc(di, df_)
    if dados_btc:
        dataframes["BTC"] = preparar_dataframe(dados_btc, fonte="coingecko")

    if not dataframes:
        logger.warning("Nenhum dado retornado")
        return

    comparativo = preparar_comparativo(dataframes)
    logger.success(f"Comparativo gerado com {len(comparativo)} registros")
    logger.info(f"\n{comparativo.tail()}")


if __name__ == "__main__":
    main()
