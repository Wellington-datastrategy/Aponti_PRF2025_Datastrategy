# Análise Exploratória de Acidentes – PRF 2025

## 📌 Sobre o projeto

Análise exploratória dos acidentes registrados nas rodovias federais brasileiras em 2025, com foco na identificação de padrões e associações relacionados aos acidentes fatais.

O projeto foi desenvolvido como atividade acadêmica de Análise de Dados, utilizando indicadores, cruzamentos entre variáveis, análise exploratória e correlação de Pearson.

---

## 🎯 Objetivo

Identificar padrões associados aos acidentes fatais, considerando:

- volume de acidentes;
- proporção de acidentes fatais;
- distribuição dos acidentes por diferentes categorias;
- comportamento dos acidentes ao longo do tempo;
- combinações entre fatores;
- associação entre variáveis numéricas e a variável-alvo.

A análise prioriza a comparação entre **volume de registros e proporção de acidentes fatais**, evitando conclusões baseadas apenas em percentuais.

---

## 📊 Base de dados

**Fonte:** Dados abertos da Polícia Rodoviária Federal (PRF)

**Período:** janeiro a dezembro de 2025

**Total de registros:** 72.529 acidentes

### Variável-alvo

`acidente_fatal`

Regra utilizada:

- `1` = acidente com pelo menos um óbito;
- `0` = acidente sem óbito.

**Taxa global de acidentes fatais:** 7,18%.

---

## 🔎 Metodologia

A análise foi desenvolvida a partir de uma abordagem exploratória e associativa.

Foram realizados:

- análise descritiva dos dados;
- criação de indicadores;
- rankings e comparações;
- análise temporal;
- análise de variáveis categóricas;
- cruzamentos entre fatores;
- análise de combinações de fatores;
- correlação de Pearson entre variáveis numéricas e `acidente_fatal`.

Para os cruzamentos de combinações de fatores, foi adotado o critério mínimo de **500 registros por combinação**, buscando maior estabilidade na interpretação dos percentuais.

### Critérios de interpretação

A análise considera principalmente:

**Volume → Proporção de acidentes fatais → Comparação com a taxa global → Hipótese a investigar → Limitação**

Correlação estatística é interpretada como **associação**, não como evidência de causalidade.

---

## 📈 Principais resultados

A análise mostrou que o maior volume de registros não corresponde necessariamente à maior proporção de acidentes fatais.

Entre os tipos de acidente analisados, destacaram-se:

- **Colisão frontal:** 29,46% de acidentes fatais;
- **Atropelamento de pedestre:** 29,51% de acidentes fatais.

Ambos apresentam proporções superiores à taxa global de **7,18%**.

Também foram analisadas combinações entre tipo de acidente e condição meteorológica. Entre as combinações com pelo menos 500 registros, destacaram-se proporções elevadas de acidentes fatais envolvendo atropelamentos de pedestres e colisões frontais.

---

## 📐 Correlação de Pearson

A correlação de Pearson foi utilizada para avaliar associações lineares entre variáveis numéricas e `acidente_fatal`.

Principais coeficientes observados:

| Variável | Correlação (r) |
|---|---:|
| `feridos_leves` | -0,1294 |
| `veiculos` | 0,1256 |
| `ignorados` | 0,1177 |
| `pessoas` | 0,1064 |
| `feridos` | -0,1002 |
| `feridos_graves` | 0,0322 |
| `ilesos` | -0,0092 |

Os resultados indicam associações lineares de baixa intensidade.

**Importante:** os coeficientes não devem ser interpretados como relações causais.

---

## 📁 Estrutura do projeto

```text
Analise_exploratoria_Indicadores_fatores_associados_PFR2025/
│
├── dados/
│   └── dados_abertos_prf-datatran2025.csv
│
├── excel/
│   └── Novos Indicadores_Acidentes_PRF_2025.xlsx
│
├── graficos/
│   ├── Acidentes_fatais_por_tipo_de_acidentes_e_condições_Meteorológicas - PRF2025.png
│   ├── correlacao_pearson_acidente_fatal.png
│   ├── mapa_calor_tipo_acidente_condicao.png
│   └── mapa_calor_tipo_acidente_fase_dia.png
│
├── scripts/
│   ├── correlacoes_prf.py
│   ├── grafico_correlacao_pearson.py
│   ├── mapa_calor_tipo_condicao.py
│   └── mapa_calor_tipo_fase.py
│
├── relatorio/
│   └── Relatorio_Analitico_EDA_PRF2025.docx
│
├── docs/
│   └── PRF 2025 _ 5 NOVOS INDICADORES E 2 CORRELAÇÕES.pptx
│
└── README.md