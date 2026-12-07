from src.dados import carregar_focos, preparar_clima
from src.graficos import (
    grafico_focos_por_mes,
    grafico_top_municipios,
    grafico_focos_e_risco,
)


def main():
    print("Carregando dados...")
    df = carregar_focos("dados/brutos")
    df_clima = preparar_clima(df)
    print(f"{len(df)} focos carregados ({len(df_clima)} com dados de clima completos)")

    grafico_focos_por_mes(df, "graficos/focos_por_mes.png")
    grafico_top_municipios(df, "graficos/top10_municipios.png")
    grafico_focos_e_risco(df_clima, "graficos/focos_e_risco_por_mes.png")
    print("Gráficos salvos na pasta graficos/")


if __name__ == "__main__":
    main()