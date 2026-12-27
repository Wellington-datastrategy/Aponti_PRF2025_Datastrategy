# Aponti_PRF2025_Datastrategy

Análise dos acidentes registrados pela Polícia Rodoviária Federal (PRF) nas rodovias federais em 2025, com dados abertos. O repositório reúne os quatro módulos do projeto desenvolvido na formação em Análise de Dados da Aponti: Excel, análise exploratória, SQL e preparação de dados com Python.

## Pergunta central

Onde, quando e em quais condições registradas os acidentes fatais aparecem em maior volume e em maior proporção?

## Módulos

| Pasta | Conteúdo | Ferramentas |
|---|---|---|
| [Unidade01_PRF2025](Unidade01_PRF2025/) | Consolidação da Unidade 01: exploração inicial em Excel e primeiras versões das etapas de SQL e Python | Excel, SQLite, Python |
| [Unidade02_PRF2025](Unidade02_PRF2025/) | Novos indicadores, cruzamentos entre fatores, correlação de Pearson e relatório analítico | Excel, Python |
| [Unidade03_PRF2025](Unidade03_PRF2025/) | Auditoria, indicadores, análises bivariadas, views e exportação de resultados | SQLite, DuckDB |
| [Unidade04_PRF2025](Unidade04_PRF2025/) | Tratamento dos dados e geração das bases analítica (44 colunas) e modelável (19 colunas) | Python, Jupyter |

As pastas `Unidade01_PRF2025/03_PRF2025_SQL` e `Unidade01_PRF2025/04_PRF2025_Python` guardam versões anteriores. As versões mais recentes estão em `Unidade03_PRF2025` e `Unidade04_PRF2025`.

## Base de dados

- **Fonte:** Dados Abertos da PRF, arquivo `dados_abertos_prf-datatran2025.csv`
- **Período:** 01/01/2025 a 31/12/2025
- **Unidade de análise:** ocorrência de acidente
- **Dimensão:** 72.529 ocorrências e 30 campos
- **Leitura:** separador `;` e codificação `latin1`
- **Variável-alvo:** `acidente_fatal = 1` quando `mortos >= 1`; caso contrário, `0`

O CSV original é preservado sem alterações. As transformações são gravadas em arquivos separados.

## Indicadores de referência

| Indicador | Cálculo | Valor |
|---|---|---:|
| Taxa global de acidentes fatais | 5.210 / 72.529 ocorrências | 7,18% |
| Letalidade | 6.043 mortos / 89.593 vítimas (mortos + feridos) | 6,74% |

São medidas diferentes: a primeira conta acidentes, a segunda conta pessoas.

## Como executar

```bash
git clone https://github.com/Wellington-datastrategy/Aponti_PRF2025_Datastrategy.git
cd Aponti_PRF2025_Datastrategy
```

- **SQL:** abra `Unidade03_PRF2025/proj_prf_sql.db` no DB Browser for SQLite. As consultas das atividades 1 a 5 usam DuckDB e devem ser executadas a partir da pasta `Unidade03_PRF2025`.
- **Python:** abra `Unidade04_PRF2025/notebooks/Modulo4_Preparacao_Dados_PRF2025.ipynb` com a pasta `notebooks` como diretório de trabalho.
- **Gráficos do Módulo 02:** execute os scripts a partir de `Unidade02_PRF2025/excel`, onde está a planilha que eles leem.

## Limitações

- Os resultados mostram associação, não causalidade.
- As causas são classificações registradas pela PRF, não causas comprovadas.
- Não há dados de tráfego nem de extensão das rodovias. Volume de acidentes, portanto, não equivale a risco.
- Percentuais de grupos pequenos são instáveis. Os filtros de volume mínimo variam: em geral, 100 ocorrências no SQL e 500 na análise exploratória.

## Situação

- **Concluído:** exploração inicial, indicadores, consultas SQL e primeira versão das bases em Python.
- **Pendente:** corrigir a conversão de `km` no Módulo 04 (vírgula decimal), reexecutar o notebook do zero e conciliar os resultados entre os módulos.
- **Não iniciado:** modelagem preditiva, que depende dessa revisão.

## Autoria

Wellington Lima, turma 03/2026 de Análise de Dados.
