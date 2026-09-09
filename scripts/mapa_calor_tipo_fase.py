import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Arquivo Excel
arquivo = "Novos Indicadores_Acidentes_PRF_2025.xlsx"

# Ler a base
df = pd.read_excel(arquivo, sheet_name="Dados_PRF2025")

# Criar tabela de proporção de acidentes fatais
tabela = pd.pivot_table(
    df,
    values="acidente_fatal",
    index="tipo_acidente",
    columns="fase_dia",
    aggfunc="mean"
)

# Organizar as fases do dia
ordem_fases = [
    "Amanhecer",
    "Anoitecer",
    "Plena Noite",
    "Pleno dia"
]

tabela = tabela.reindex(columns=ordem_fases)

# Criar mapa de calor
plt.figure(figsize=(10, 8))

sns.heatmap(
    tabela * 100,
    annot=True,
    fmt=".2f",
    cmap="RdYlBu_r",
    linewidths=0.5,
    cbar_kws={"label": "% de acidentes fatais"}
)

plt.title(
    "Proporção de acidentes fatais por tipo de acidente e fase do dia — PRF 2025",
    fontsize=13
)

plt.xlabel("Fase do dia")
plt.ylabel("Tipo de acidente")

plt.tight_layout()

# Salvar imagem
plt.savefig(
    "mapa_calor_tipo_acidente_fase_dia.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()