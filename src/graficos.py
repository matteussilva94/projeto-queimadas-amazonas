import matplotlib.pyplot as plt


def grafico_focos_por_mes(df, caminho_saida):
    """Gera o gráfico de linhas de focos por mês, uma linha para cada ano."""
    focos_mes = df.groupby(["Ano", "Mes"]).size().unstack("Ano")
    focos_mes.plot(kind="line", marker="o", figsize=(10, 5))
    plt.title("Focos de queimadas por mês no Amazonas")
    plt.xlabel("Mês")
    plt.ylabel("Número de focos")
    plt.xticks(range(1, 13))
    plt.savefig(caminho_saida, dpi=150, bbox_inches="tight")
    plt.close()


def grafico_top_municipios(df, caminho_saida, n=10):
    """Gera o gráfico de barras com os municípios que mais tiveram focos."""
    top = df["Municipio"].value_counts().head(n)
    top.sort_values().plot(kind="barh", figsize=(10, 5))
    plt.title(f"Top {n} municípios por focos de queimadas")
    plt.xlabel("Número de focos")
    plt.ylabel("Município")
    plt.savefig(caminho_saida, dpi=150, bbox_inches="tight")
    plt.close()


def grafico_focos_e_risco(df_clima, caminho_saida):
    """Gera o gráfico com barras de focos e linha de risco de fogo médio por mês."""
    resumo_mes = df_clima.groupby("Mes").agg(
        focos=("Mes", "size"),
        risco_fogo=("RiscoFogo", "mean"),
    )

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.bar(resumo_mes.index, resumo_mes["focos"], color="tab:orange")
    ax1.set_xlabel("Mês")
    ax1.set_ylabel("Número de focos")
    ax1.set_xticks(range(1, 13))

    ax2 = ax1.twinx()
    ax2.plot(resumo_mes.index, resumo_mes["risco_fogo"], color="tab:red", marker="o")
    ax2.set_ylabel("Risco de fogo médio (0 a 1)")

    plt.title("Focos de queimadas e risco de fogo médio por mês")
    plt.savefig(caminho_saida, dpi=150, bbox_inches="tight")
    plt.close()