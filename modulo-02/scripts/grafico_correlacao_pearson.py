import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# CORRELAÇÃO DE PEARSON COM ACIDENTE_FATAL — PRF 2025
# ==========================================================

arquivo = "Novos Indicadores_Acidentes_PRF_2025.xlsx"

# Ler a base
df = pd.read_excel(arquivo, sheet_name="Dados_PRF2025")

# Variáveis analisadas no estudo
variaveis = [
    "feridos_leves",
    "veiculos",
    "ignorados",
    "pessoas",
    "feridos",
    "feridos_graves",
    "ilesos"
]

# Calcular correlação de Pearson com acidente_fatal
correlacoes = df[variaveis + ["acidente_fatal"]].corr()["acidente_fatal"]
correlacoes = correlacoes.drop("acidente_fatal").sort_values()

# Criar gráfico
plt.figure(figsize=(10, 6))

barras = plt.barh(
    correlacoes.index,
    correlacoes.values
)

# Linha de referência em zero
plt.axvline(0, linewidth=1)

# Valores nas barras
for barra, valor in zip(barras, correlacoes.values):
    plt.text(
        valor + (0.005 if valor >= 0 else -0.005),
        barra.get_y() + barra.get_height() / 2,
        f"{valor:.4f}",
        va="center",
        ha="left" if valor >= 0 else "right"
    )

plt.title(
    "Correlação de Pearson das variáveis numéricas com acidentes fatais — PRF 2025",
    fontsize=13
)

plt.xlabel("Coeficiente de correlação de Pearson (r)")
plt.ylabel("Variável")

plt.xlim(-0.15, 0.15)
plt.grid(axis="x", linestyle="--", alpha=0.3)

plt.tight_layout()

# Salvar
plt.savefig(
    "correlacao_pearson_acidente_fatal.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()