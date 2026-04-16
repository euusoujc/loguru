#%%
import streamlit as st
from datetime import date, timedelta
from pathlib import Path

from config_logger import configurar_logger
from api import buscar_cotacao, buscar_btc, MOEDAS
from relatorio import preparar_dataframe, preparar_comparativo, calcular_resumo
from loguru import logger

# Configura logger uma única vez na entrada da aplicação
configurar_logger(caminho="logs", nome="cotacoes")
logger.info("Aplicação iniciada")

st.set_page_config(page_title="Cotações", page_icon="💱", layout="wide")
st.title("💱 Cotações — Dólar, Euro e BTC")

col1, col2 = st.columns(2)
with col1:
    data_inicio = st.date_input(
        "Data início", value=date.today() - timedelta(days=30))
with col2:
    data_fim = st.date_input("Data fim", value=date.today())

if st.button("Consultar"):
    fmt = "%m-%d-%Y"
    di = data_inicio.strftime(fmt)
    df_ = data_fim.strftime(fmt)

    logger.info(f"Consulta iniciada — {di} até {df_}")

    with st.spinner("Consultando APIs..."):
        dataframes = {}

        for nome, codigo in MOEDAS.items():
            dados = buscar_cotacao(codigo, di, df_)
            if dados:
                dataframes[nome] = preparar_dataframe(dados, fonte="bcb")

        dados_btc = buscar_btc(di, df_)
        if dados_btc:
            dataframes["BTC"] = preparar_dataframe(
                dados_btc, fonte="coingecko")

    if not dataframes:
        st.error("Nenhum dado retornado.")
        logger.warning("Nenhum dado retornado para o período selecionado")
    else:
        logger.success(f"Dados carregados para: {list(dataframes.keys())}")

        for nome, df in dataframes.items():
            resumo = calcular_resumo(df)
            icone = "₿" if nome == "BTC" else "💵" if nome == "Dólar" else "💶"
            st.subheader(f"{icone} {nome}")

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Atual",  f"R$ {resumo['atual']:,.4f}")
            c2.metric("Mínima", f"R$ {resumo['minimo']:,.4f}")
            c3.metric("Máxima", f"R$ {resumo['maximo']:,.4f}")
            c4.metric("Média",  f"R$ {resumo['media']:,.4f}")

            st.line_chart(df.set_index("Data")["Venda"])
            st.divider()

        st.subheader("📊 Comparativo (base 100)")
        st.caption(
            "Valores normalizados para comparação proporcional entre as moedas.")
        comparativo = preparar_comparativo(dataframes)
        normalizado = (comparativo / comparativo.iloc[0]) * 100
        st.line_chart(normalizado)

        with st.expander("Ver dados completos"):
            st.dataframe(comparativo, use_container_width=True)

# %%
