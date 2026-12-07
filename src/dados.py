from pathlib import Path
import pandas as pd


def carregar_focos(pasta):
    arquivos = sorted(Path(pasta).glob("focos_amazonas_*.csv"))
    df = pd.concat([pd.read_csv(a) for a in arquivos], ignore_index=True)
    df["DataHora"] = df["DataHora"].str.replace("\ufeff", "", regex=False).str.strip()
    df["DataHora"] = pd.to_datetime(df["DataHora"], format="%Y/%m/%d %H:%M:%S")
    df["Ano"] = df["DataHora"].dt.year
    df["Mes"] = df["DataHora"].dt.month
    return df


def preparar_clima(df):
    """Remove linhas sem dados de clima e troca o código -999 do RiscoFogo por vazio."""
    df_clima = df.dropna(subset=["DiaSemChuva", "Precipitacao", "RiscoFogo"]).copy()
    df_clima["RiscoFogo"] = df_clima["RiscoFogo"].mask(df_clima["RiscoFogo"] < 0)
    return df_clima