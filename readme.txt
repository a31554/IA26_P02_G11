PROJETO 02 - INTELIGENCIA ARTIFICIAL
Grupo: G11

REPOSITORIO GITHUB (privado)
Nome:  IA26_P02_G11
Link:  https://github.com/<UTILIZADOR>/IA26_P02_G11
(O docente foi adicionado ao repositorio como colaborador.)

ELEMENTOS DO GRUPO
- Afonso Macedo, n.o 31554
- Diogo Rocha, n.o 29339
- Henrique Ribeiro, n.o 29325
- Rafael Matos, n.o 29343

DATASET
Statlog (German Credit Data) - UCI Machine Learning Repository
https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data
1000 clientes de um banco, 20 variaveis e a classe (bom ou mau pagador).
Foi usado um unico dataset, por isso ha um unico notebook de EDA.

CONTEUDO
00_projeto02.ipynb     Introducao, objetivos e conclusoes do projeto
01_eda.ipynb           Analise exploratoria de dados
02_classify.ipynb      Aprendizagem supervisionada (arvore de decisao implementada de raiz)
03_clusters.ipynb      Aprendizagem nao supervisionada (K-Means implementado de raiz)
04_assoc_rules.ipynb   Regras de associacao (Apriori implementado de raiz)
data/                  german_credit.csv e german_credit_legivel.csv
requirements.txt       Bibliotecas necessarias
README.md              Descricao do projeto

COMO EXECUTAR
1. Descompactar o ZIP mantendo a pasta data/ ao lado dos notebooks.
2. Instalar as bibliotecas: pip install -r requirements.txt
3. Abrir os notebooks (jupyter notebook) e executar de cima para baixo (Run All),
   pela ordem 01, 02, 03, 04. Cada um demora menos de 2 minutos.
   Os notebooks ja vao entregues executados, com todos os resultados visiveis.

NOTAS
- A arvore de decisao, o K-Means e o Apriori foram implementados de raiz.
  Usa-se numpy e pandas apenas para manipular dados, e matplotlib/seaborn para graficos.
- O notebook 01 grava os dados processados em data/processados/ ao ser executado.
