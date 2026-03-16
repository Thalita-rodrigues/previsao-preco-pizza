# Projeto: Previsão de Preço de Pizzas com Streamlit

### Voltar à base é sempre muito produtivo. Pensando nisso, em vez de apenas aprender, resolvi também compartilhar conhecimento e ajudar quem está começando nos estudos de Machine Learning. 🚀
A Aplicação web simples foi pensada em unir o útil ao agradável, já que eu adoro pizza e estou em uma jornada de revisar a base dos meus conhecimentos. A aplicação visa prever o preço de uma pizza a partir do diametro, usando Regressão Linear com scikit-learn para iniciantes.

## Visão geral

O projeto possui duas versoes do app:

- `app.py`: versao básica, com treino do modelo ao clicar no botão de previsão.
- `app1.py`: versão mais completa, com cachê de dados/modelo, alerta de faixa de treino, gráficos e métricas do modelo.
- Eu fiz duas versões, o *app.py* sendo a primeira, para que você faça com conhecimento prévio sendo mais fácil de entender e aplicar e o *app1.py* para que você consiga aplicar de uma forma mais robusta.

Os dados usados no treino estao no arquivo `pizzas.csv`.

## Tecnologias utilizadas

- Python
- Streamlit
- Pandas
- scikit-learn
- Matplotlib 

## Estrutura do projeto

```text
pizza
│
├── notebooks
│   └── teste.ipynb
│
├── src
│   ├── app.py
│   └── app1.py
│   └── pizzas.csv
|
├── requirements.txt
├── README.md
└── .gitignore
```

## Como funciona a previsão

O modelo aprende uma relação linear entre diametro e preco com base no CSV:

$$
preco = coeficiente \cdot diametro + intercepto
$$

No conjunto atual, os dados sao perfeitamente lineares (diametro de 20 a 40 cm e preco de 50 a 100), entao o ajuste tende a ser muito bom.

## Como executar

1. Crie/ative um ambiente virtual (opcional, mas recomendado).
2. Instale as dependencias:

```bash
pip install -r requirements.txt
```

3. Rode uma das aplicações:

Versão básica:

```bash
cd src
streamlit run app.py
```

Versão completa:

```bash
cd src
streamlit run app1.py
```

4. Abra no navegador a URL exibida no terminal (normalmente `http://localhost:8501`).

## Funcionalidades

### `app.py`

- Entrada de diametro via campo numerico.
- Treino e previsao ao clicar em "Prever Preco".
- Exibicao do preco previsto formatado em reais.

### `app1.py`

- Configuracao de pagina com titulo e icone.
- Cache de leitura de dados (`@st.cache_data`).
- Cache de treino do modelo (`@st.cache_resource`).
- Aviso quando o diametro informado esta fora da faixa de treino.
- Visualizacao de dados reais e linha prevista.
- Exibicao de metricas: coeficiente, intercepto e $R^2$.

## Arquivos de apoio

- `teste.ipynb`: notebook para testes/experimentos.

