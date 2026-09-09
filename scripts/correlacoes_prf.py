import pandas as pd

# ==========================================================
# ANÁLISE DE CORRELAÇÃO — ACIDENTES PRF 2025
# ==========================================================

arquivo = "Novos Indicadores_Acidentes_PRF_2025.xlsx"

# Carregar base
df = pd.read_excel(arquivo, sheet_name="Dados_PRF2025")

# Variáveis numéricas selecionadas para análise
variaveis = [
    "pessoas",
    "veiculos",
    "feridos_leves",
    "feridos_graves",
    "ilesos",
    "ignorados",
    "feridos"
]

# Matriz de correlação com o indicador-alvo
correlacoes = df[variaveis + ["acidente_fatal"]].corr()["acidente_fatal"]

# Remover o próprio indicador-alvo
correlacoes = correlacoes.drop("acidente_fatal")

# Ordenar pela força absoluta da correlação
correlacoes = correlacoes.reindex(
    correlacoes.abs().sort_values(ascending=False).index
)

print("\n==============================================")
print("CORRELAÇÕES COM ACIDENTE_FATAL")
print("==============================================")

for variavel, valor in correlacoes.items():
    print(f"{variavel:20} {valor:.4f}")
    print("\n==============================================")
print("VERIFICAÇÃO DAS VARIÁVEIS")
print("==============================================")

print("\nRelação: feridos_leves + feridos_graves = feridos")
print(
    "Resultado:",
    (df["feridos_leves"] + df["feridos_graves"]).equals(df["feridos"])
)

print("\nRelação entre pessoas e seus componentes:")
print(
    df[["pessoas", "feridos_leves", "feridos_graves", "ilesos", "ignorados", "mortos"]]
    .head(10)
)