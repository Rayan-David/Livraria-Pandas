# 📚 Análise Exploratória de Dados — Livraria com Pandas

Este repositório contém um projeto de **Análise Exploratória de Dados (EDA)** desenvolvido em Python com a biblioteca **Pandas**, aplicado às vendas de uma livraria (`livros.csv`). O projeto abrange desde a inspeção inicial da base e criação de indicadores até filtros condicionais, agrupamentos e exportação de um relatório consolidado por gênero literário (`resumo_genero.csv`).

## 📁 Estrutura do Repositório

```text
Livraria-Pandas-master/
├── livraria.ipynb      # Notebook Jupyter com toda a análise passo a passo e resultados
├── livraria.py         # Script Python para leitura inicial e cálculo do valor total
├── livros.csv          # Base de dados principal contendo os registros de vendas (50 linhas x 6 colunas)
└── resumo_genero.csv   # Arquivo de saída gerado com o faturamento total consolidado por gênero
```

## 🔍 O que foi abordado neste projeto?

O fluxo de desenvolvimento aplica conceitos essenciais de manipulação de dados tabulares, dialogando diretamente com operações de Bancos de Dados Relacionais:

### 1. Leitura e Inspeção Inicial (`livros.csv`)
* **Importação:** Carregamento do dataset utilizando `pd.read_csv("livros.csv")`.
* **Diagnóstico Estrutural:** Verificação das primeiras linhas com `.head()` e das dimensões da tabela com `.shape` (**50 registros e 6 colunas**: `mes`, `livro`, `genero`, `quantidade`, `preco` e `canal`).

### 2. Engenharia de Atributos e Métricas Gerais (KPIs)
* **Coluna Calculada:** Criação da coluna `total` a partir da multiplicação entre `quantidade` e `preco`.
* **Indicadores de Desempenho:**
  * **Faturamento Total:** R$ 3.335,80
  * **Total de Vendas (registros):** 50 transações
  * **Ticket Médio:** R$ 66,72

### 3. Filtros Simples e Compostos
* **Filtro Simples (Canal de Venda):** Isolamento das vendas realizadas pelo canal `"Site"`, identificando **19 vendas** que somaram **R$ 1.211,20** em faturamento.
* **Filtro Composto (`&`):** Cruzamento de duas condições simultâneas (`genero == "Mangá"` e `mes == "Novembro"`), revelando **10 registros** de vendas de mangás no mês de novembro.

### 4. Agrupamentos (`groupby`) e Rankings
* **Volume de Unidades Vendidas por Gênero:**
  1. **Mangá:** 29 unidades
  2. **Fantasia:** 26 unidades
  3. **Romance:** 11 unidades
  4. **Autoajuda:** 9 unidades
  5. **Infantil:** 7 unidades
* **Faturamento por Mês:**
  1. **Novembro:** R$ 1.297,70
  2. **Outubro:** R$ 1.037,40
  3. **Setembro:** R$ 1.000,70
* **Distribuição de Pedidos por Canal:**
  * **Loja:** 20 pedidos
  * **Site:** 19 pedidos
  * **App:** 11 pedidos

### 5. Exportação de Dados (`resumo_genero.csv`)
* Consolidação do faturamento total agrupado por `genero` e exportação automática para um novo arquivo CSV utilizando `.to_csv("resumo_genero.csv")`, simulando a criação de uma tabela analítica ou *View* pronta para consumo.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Pandas** (Manipulação, filtragem, agrupamento e exportação de dados)
* **Jupyter Notebook** (Ambiente interativo de execução e análise)

## 🚀 Como Executar o Projeto

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/Livraria-Pandas-master.git
cd Livraria-Pandas-master
```

### 2. Instalar as dependências
```bash
pip install pandas jupyter
```

### 3. Executar a análise

**Via Jupyter Notebook (Análise Completa):**
```bash
jupyter notebook livraria.ipynb
```

**Via Script Python:**
```bash
python livraria.py
```

---
*Projeto desenvolvido durante os estudos de Análise de Dados com Python e Banco de Dados no curso Técnico em Desenvolvimento de Sistemas.*