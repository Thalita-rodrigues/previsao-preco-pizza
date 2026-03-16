# Documentação do Projeto - Previsão de Preço de Pizzas

## 1. Objetivo do projeto
Este projeto cria uma aplicação web simples com Streamlit para prever o preço de uma pizza com base no diâmetro, usando Regressão Linear.

Arquivos principais:
- app.py: aplicação web e lógica de previsão
- pizzas.csv: dados de treino do modelo

---

## 2. Bibliotecas utilizadas
- Streamlit: cria a interface web interativa.
- Pandas: lê e organiza os dados em formato de tabela.
- LinearRegression (scikit-learn): treina um modelo matemático para prever preço.

---

## 3. Explicação do código

### 3.1 Importações
O código começa importando as bibliotecas necessárias.

### 3.2 Leitura dos dados
O arquivo pizzas.csv é carregado em um DataFrame:
- coluna diametro: variável de entrada
- coluna preco: variável de saída

### 3.3 Criação do modelo
É criado um modelo de Regressão Linear.

### 3.4 Separação entre entrada e saída
- x recebe somente a coluna diametro
- y recebe somente a coluna preco

Isso prepara os dados no formato esperado pelo scikit-learn.

### 3.5 Interface do usuário
A aplicação mostra:
- título da página
- campo numérico para o usuário digitar o diâmetro da pizza
- botão para executar a previsão

### 3.6 Treino e previsão
Quando o botão Prever Preço é clicado:
1. O modelo é treinado com os dados de x e y.
2. O modelo recebe o diâmetro informado pelo usuário.
3. O preço previsto é exibido com duas casas decimais.

---

## 4. Como a previsão funciona (conceito)
A Regressão Linear encontra uma reta que melhor representa a relação entre diâmetro e preço.

Forma geral:
preco = a * diametro + b

Onde:
- a é o coeficiente angular (quanto o preço sobe a cada centímetro)
- b é o intercepto (valor base)

Com os dados atuais, a relação é praticamente linear e crescente: pizzas maiores custam mais.

---

## 5. Explicação do arquivo pizzas.csv
Conteúdo atual:
- diâmetro de 20 até 40
- preços de 50 até 100

Os dados seguem um padrão regular, facilitando o aprendizado do modelo.

---

## 6. Como executar o projeto
Pré-requisitos:
- Python instalado
- Bibliotecas: streamlit, pandas, scikit-learn

Passos:
1. Instalar dependências:
   pip install streamlit pandas scikit-learn

2. Na pasta do projeto, executar:
   streamlit run app.py

3. Abrir no navegador a URL mostrada no terminal (geralmente http://localhost:8501).

---

## 7. Pontos de melhoria
- Treinar o modelo apenas uma vez para evitar treino repetido a cada clique.
- Validar faixas de entrada para evitar previsões muito fora dos dados de treino.
- Exibir gráfico com os pontos reais e a linha de regressão.
- Salvar e reutilizar o modelo já treinado.

---

## 8. Resumo rápido
O app.py:
- lê dados de pizzas.csv
- treina um modelo de Regressão Linear
- recebe o diâmetro digitado pelo usuário
- prevê e mostra o preço da pizza

É um projeto inicial muito bom para aprender:
- machine learning supervisionado
- manipulação de dados com Pandas
- criação de apps de dados com Streamlit
