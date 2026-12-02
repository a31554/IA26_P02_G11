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

CONTEUDO DO ZIP
notebooks/01_eda.ipynb          Analise exploratoria de dados
notebooks/02_classify.ipynb     Classificacao (arvore de decisao implementada de raiz)
notebooks/03_clusters.ipynb     Clustering (K-Means implementado de raiz)
notebooks/04_assoc_rules.ipynb  Regras de associacao (Apriori implementado de raiz)
data/german_credit.csv          Dataset com os codigos originais
data/german_credit_legivel.csv  Dataset com categorias em texto (usado nos notebooks)
readme.txt                      Este ficheiro

COMO EXECUTAR
1. Descompactar o ZIP mantendo as pastas notebooks/ e data/ lado a lado.
2. Instalar as bibliotecas: pip install numpy pandas matplotlib seaborn jupyter
3. Abrir os notebooks na pasta notebooks/ e executar de cima para baixo
   (Run All). Sugestao de ordem: 01, 02, 03, 04.
   Cada notebook demora menos de 1 minuto.

NOTAS
- A arvore de decisao, o K-Means e o Apriori foram implementados de raiz.
  Usa-se numpy e pandas apenas para manipular dados, e matplotlib/seaborn para graficos.
- Os notebooks incluem um anexo opcional que compara com scikit-learn/mlxtend
  apenas para validar a implementacao. Nao e necessario para executar o projeto.
