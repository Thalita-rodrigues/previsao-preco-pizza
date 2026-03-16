import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Carrega os dados em uma tabela (DataFrame).
dados = pd.read_csv("pizzas.csv")

# Separa entrada (X) e saida (y).
X = dados[["diametro"]]
y = dados[["preco"]]

# Cria o modelo de regressao linear.
modelo = LinearRegression()

st.title("🍕 Previsao de Preco de Pizzas")
st.divider()

# Usuario informa o diametro da pizza.
diametro = st.number_input(
    "Digite o diametro da pizza (cm)",
    min_value=0,
    max_value=100,
    value=30,
    step=1,
)

if st.button("Prever preco"):
    # Treina o modelo com os dados do CSV.
    modelo.fit(X, y)

    # Faz a previsao para o diametro informado.
    preco_previsto = modelo.predict([[diametro]])

    st.success(f"Preco previsto para {diametro} cm: R$ {preco_previsto[0][0]:.2f}")