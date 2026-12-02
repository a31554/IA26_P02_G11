# IA26_P02_G11 — Projeto 02 de Inteligência Artificial

Análise de risco de crédito com o dataset **Statlog (German Credit Data)** (UCI), aplicando três técnicas
de aprendizagem automática **implementadas de raiz**.

## Grupo
| Nome | Número |
|---|---|
| Afonso Macedo | 31554 |
| Diogo Rocha | 29339 |
| Henrique Ribeiro | 29325 |
| Rafael Matos | 29343 |

## Estrutura
```
├── data/
│   ├── german_credit.csv            # códigos originais
│   └── german_credit_legivel.csv    # categorias em texto
├── notebooks/
│   ├── 01_eda.ipynb                 # análise exploratória
│   ├── 02_classify.ipynb            # árvore de decisão (do zero)
│   ├── 03_clusters.ipynb            # K-Means (do zero)
│   └── 04_assoc_rules.ipynb         # Apriori (do zero)
├── criar_zip.py                     # cria o ZIP de submissão
└── README.md
```

## Como executar
```
pip install numpy pandas matplotlib seaborn jupyter
jupyter notebook notebooks/
```
Executar os notebooks por ordem (01 a 04).

## Resumo
| Notebook | Objetivo | Resultado principal |
|---|---|---|
| 01_eda | Conhecer os dados e preparar decisões | ✏️ |
| 02_classify | Prever maus pagadores | ✏️ |
| 03_clusters | Segmentar clientes | ✏️ |
| 04_assoc_rules | Descobrir combinações associadas ao incumprimento | ✏️ |
