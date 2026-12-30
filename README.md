# IA26_P02_G11 — Projeto 02 de Inteligência Artificial

Análise de **risco de crédito** com o dataset **Statlog (German Credit Data)**, aplicando três técnicas de
aprendizagem automática **implementadas de raiz** (sem bibliotecas de ML): árvore de decisão, K-Means e Apriori.

**Unidade curricular:** Inteligência Artificial 2026-27 | **Grupo:** G11

## Grupo
| Nome | Número |
|---|---|
| Afonso Macedo | 31554 |
| Diogo Rocha | 29339 |
| Henrique Ribeiro | 29325 |
| Rafael Matos | 29343 |

## Dataset
- **Nome:** Statlog (German Credit Data), 1000 clientes, 20 variáveis + classe (700 bons / 300 maus pagadores).
- **Fonte:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data) (também no OpenML como `credit-g`). Autor original: Prof. Hans Hofmann, Universidade de Hamburgo.
- **Enquadramento:** crédito bancário com variáveis de habitação (`habitacao`, `propriedade`) e finalidades ligadas à casa (mobiliário, eletrodomésticos, reparações).
- **Ficheiros em `data/`:**
  - `german_credit_legivel.csv`: nomes de colunas e categorias em português, classe `bom pagador` / `mau pagador`. É o ficheiro usado na análise e na modelação dos quatro notebooks.
  - `german_credit.csv`: códigos originais (`Attribute1`…`Attribute20`) e classe 1/2. Só é carregado no `01_eda`, para referência; não é usado na árvore nem no K-Means.

## Estrutura
```
├── data/
│   ├── german_credit.csv
│   └── german_credit_legivel.csv
├── notebooks/
│   ├── 00_projeto02.ipynb       # introdução, objetivos e conclusões
│   ├── 01_eda.ipynb             # análise exploratória + objetivos de negócio (entrega preliminar)
│   ├── 02_classify.ipynb        # árvore de decisão de raiz
│   ├── 03_clusters.ipynb        # K-Means de raiz
│   └── 04_assoc_rules.ipynb     # Apriori de raiz
├── requirements.txt 
└── README.md

```

## Como executar
Requer **Python 3.10 ou superior** (o Apriori usa `int.bit_count()`).

```bash
pip install numpy pandas matplotlib seaborn jupyter
jupyter notebook notebooks/
```
Executar os notebooks por ordem (01 a 04). Cada notebook localiza sozinho a pasta `data/`
(funciona a partir de `notebooks/`, da raiz do projeto ou da pasta dos CSV). As sementes aleatórias
estão fixas (`SEED = 42`), por isso os resultados são reproduzíveis.

## Notebooks, objetivos e resultados principais
| Notebook | Objetivo de negócio | Método (de raiz) | Resultado principal |
|---|---|---|---|
| `01_eda` | Conhecer os dados e fundamentar a preparação | EDA: nulos, duplicados, outliers (IQR), correlações, taxa de incumprimento por categoria | Sem nulos nem duplicados; classes 70/30; `conta_corrente` é a variável mais discriminante |
| `02_classify` | Prever maus pagadores, minimizando falsos negativos | Árvore de decisão (Gini/entropia), hiperparâmetros `max_depth`, `min_samples_split`, `min_samples_leaf`, `criterio`; validação cruzada estratificada e grid search | Melhor modelo: entropia, profundidade 6, split 20, leaf 10. Teste: accuracy 68,0%, precision 45,7%, recall 35,0%, F1 0,396 |
| `03_clusters` | Segmentar clientes em perfis de crédito e risco | K-Means (k-means++, `n_init`, `tol`, `max_iter`), `log1p` + z-score, inércia e silhouette | K = 4 (silhouette 0,183); risco por cluster entre 18,2% e 37,1% de maus pagadores |
| `04_assoc_rules` | Encontrar combinações de características associadas ao (in)cumprimento | Apriori com bitmasks, regras por support, confidence e lift | 17 435 conjuntos e 45 748 regras com `min_support=0,05`; 57 regras para mau pagador com lift ≥ 1,3 (lift máx. ≈ 2,07) |

### Nota sobre a interpretação dos resultados
- A accuracy isolada engana (o baseline «sempre bom pagador» tem 70%), por isso a avaliação dá prioridade ao **recall** e ao **F1** da classe `mau pagador`.
- O recall da árvore é baixo (35%) e o teste tem apenas 60 maus pagadores, pelo que as diferenças entre modelos no teste são sensíveis à amostra.
- As silhouettes do K-Means são baixas para todos os K (0,15 a 0,19): os segmentos sobrepõem-se.
- As regras de incumprimento têm suporte de 5% a 8% e confiança máxima de cerca de 62%: são sinais de alerta, não critérios automáticos.
- A **duração do crédito** está associada ao risco nos três métodos. A `conta_corrente` é central na árvore de decisão (primeira divisão) e nas regras de associação (saldo negativo ligado ao incumprimento, «sem conta» ao bom pagamento), mas não foi usada na construção dos clusters. As regras mostram ainda que poupanças baixas, combinadas com outros fatores, aparecem associadas ao incumprimento.

## Requisitos do guião cumpridos
| Requisito | Onde |
|---|---|
| Fonte e metadados do dataset, EDA | `01_eda` (secções 1 a 7) |
| Objetivos de negócio (classificação, clustering, regras) | `01_eda` (secção 8.3) e secção 1 de cada notebook |
| Árvore de decisão sem bibliotecas, 3+ hiperparâmetros, avaliação e otimização | `02_classify` |
| K-Means sem bibliotecas, escolha de K, análise dos clusters | `03_clusters` |
| Apriori com ajuste de parâmetros | `04_assoc_rules` |
| Análise dos resultados e lições aprendidas | Última secção de cada notebook |

## Bibliotecas usadas
`numpy` e `pandas` (manipulação de dados) e `matplotlib` / `seaborn` (gráficos). Toda a lógica dos algoritmos,
das métricas, da divisão treino/teste e da validação cruzada está escrita pelo grupo.

Link do Github:
https://github.com/a31554/IA26_P02_G11.git
