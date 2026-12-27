import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================================
# MAPA DE CALOR — TIPO DE ACIDENTE × CONDIÇÃO METEOROLÓGICA
# PRF 2025
# ==========================================================

# Arquivo Excel
arquivo = "Novos Indicadores_Acidentes_PRF_2025.xlsx"

# Ler a base
df = pd.read_excel(arquivo, sheet_name="Dados_PRF2025")

# Ordem das condições meteorológicas
ordem_condicoes = [
    "Céu Claro",
    "Chuva",
    "Garoa/Chuvisco",
    "Ignorado",
    "Nevoeiro/Neblina",
    "Nublado",
    "Sol"
]

# Calcular proporção de acidentes fatais
tabela = (
    df.groupby(["tipo_acidente", "condicao_metereologica"])["acidente_fatal"]
    .mean()
    .unstack()
    * 100
)

# Organizar colunas
tabela = tabela.reindex(columns=ordem_condicoes)

# Criar o mapa de calor
plt.figure(figsize=(14, 10))

sns.heatmap(
    tabela,
    annot=True,
    fmt=".2f",
    cmap="RdYlBu_r",
    linewidths=0.5,
    cbar_kws={"label": "% de acidentes fatais"}
)

plt.title(
    "Proporção de acidentes fatais por tipo de acidente e condição meteorológica — PRF 2025",
    fontsize=14
)

plt.xlabel("Condição meteorológica")
plt.ylabel("Tipo de acidente")

plt.tight_layout()

# Salvar gráfico
plt.savefig(
    "mapa_calor_tipo_acidente_condicao.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()