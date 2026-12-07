# Focos de queimadas no Amazonas (2023-2025)

Análise exploratória dos focos de queimadas detectados por satélite no estado do Amazonas, feita com Python e pandas.

## Perguntas respondidas

- Em quais meses os focos se concentram?
- Quais municípios tiveram mais focos?
- Como o risco de fogo se comporta ao longo do ano?

## Dados

- **Fonte:** BDQueimadas, do INPE (Programa Queimadas).
- **Recorte:** estado do Amazonas, de janeiro de 2023 a dezembro de 2025, satélite de referência do próprio INPE.
- **Tamanho:** 49.645 focos, em um arquivo CSV por ano (`dados/brutos/`).

## Principais resultados

- **O fogo é sazonal.** De julho a outubro ficam cerca de 93% dos focos de 2023, 94% de 2024 e 87% de 2025.
- **2024 foi o ano mais intenso** (25.499 focos), e **2025 teve o menor número** (4.545).
- **Os focos se concentram em poucos municípios.** Apuí, Lábrea e Novo Aripuanã somam cerca de 39% do total, e os 10 primeiros, cerca de 71%.
- **O risco de fogo médio acompanha os focos**, com pico em agosto (0,63).

![Focos por mês](graficos/focos_por_mes.png)
![Top 10 municípios](graficos/top10_municipios.png)
![Focos e risco de fogo](graficos/focos_e_risco_por_mes.png)

## Limitações

- A tabela só tem **dias em que houve foco**, então os dados não permitem concluir que a seca causa o fogo.
- O ranking de municípios conta **focos brutos**, sem considerar a área de cada município.
- 283 focos (cerca de 0,6%) não tinham dados de clima e foram excluídos da análise de risco de fogo. Outros 454 tinham o risco de fogo registrado com o código -999, tratado como valor ausente.

## Como executar

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

Os gráficos são gerados na pasta `graficos/`. A exploração passo a passo está em `notebooks/01_exploracao.ipynb`.

## Ferramentas

Python 3.13, pandas, matplotlib.

## Autor

Matteus Almeida da Silva - https://www.linkedin.com/in/matteus-silva-26047b227/