# IA26_P02_G11 — Projeto 02 de Inteligência Artificial

Análise de risco de crédito com o dataset **Statlog (German Credit Data)** (UCI), aplicando três técnicas de
aprendizagem automática **implementadas de raiz**: árvore de decisão, K-Means e Apriori.

## Grupo G11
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
├── 00_projeto02.ipynb               # introdução, objetivos e conclusões
├── 01_eda.ipynb                     # análise exploratória
├── 02_classify.ipynb                # árvore de decisão (do zero)
├── 03_clusters.ipynb                # K-Means (do zero)
├── 04_assoc_rules.ipynb             # Apriori (do zero)
├── criar_zip.py                     # cria o ZIP de submissão
├── requirements.txt
└── readme.txt
```

## Como executar
```
pip install -r requirements.txt
jupyter notebook
```
Executar os notebooks por ordem (01 a 04). Cada um demora menos de 2 minutos.

## Resumo dos resultados
| Notebook | Objetivo | Resultado principal |
|---|---|---|
| 01_eda | Conhecer os dados | Classes 70/30; a conta corrente é a variável mais discriminante (49,3% de maus com saldo negativo contra 11,7% sem conta) |
| 02_classify | Prever maus pagadores | Árvore de 4 folhas com custo médio de 0,61 ± 0,07 por cliente (10 divisões), contra 1,50 (aprovar todos) e 0,70 (recusar todos); AUC 0,715 |
| 03_clusters | Segmentar clientes | K=4; segmentos com 37,1% e 18,2% de maus pagadores contra 30% de média; silhouette 0,183 |
| 04_assoc_rules | Regras de risco | Regras com confiança até 62% (lift 2,07); perfis seguros (sem conta corrente) com 97% a 98% de bons pagadores |

## Dataset
Hofmann, H. (1994). Statlog (German Credit Data) [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5NC77 (CC BY 4.0).
