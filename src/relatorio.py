import pandas as pd


def preparar_dataframe(dados: list[dict], fonte: str = "bcb") -> pd.DataFrame:
    df = pd.DataFrame(dados)

    if fonte == "bcb":
        df["dataHoraCotacao"] = pd.to_datetime(df["dataHoraCotacao"])
    else:
        df["dataHoraCotacao"] = pd.to_datetime(df["dataHoraCotacao"], unit="ms")

    df["Data"] = df["dataHoraCotacao"].dt.date
    df = df.rename(columns={
        "cotacaoCompra": "Compra",
        "cotacaoVenda":  "Venda",
    })
    df = (
        df.groupby("Data")[["Compra", "Venda"]]
        .mean()
        .reset_index()
        .sort_values("Data")
    )

    return df


def preparar_comparativo(dados_por_moeda: dict[str, pd.DataFrame]) -> pd.DataFrame:
    frames = []
    for nome, df in dados_por_moeda.items():
        temp = df[["Data", "Venda"]].copy()
        temp = temp.rename(columns={"Venda": nome})
        temp = temp.set_index("Data")
        frames.append(temp)

    return pd.concat(frames, axis=1).sort_index()


def calcular_resumo(df: pd.DataFrame) -> dict:
    return {
        "atual":  df["Venda"].iloc[-1],
        "minimo": df["Venda"].min(),
        "maximo": df["Venda"].max(),
        "media":  df["Venda"].mean(),
    }