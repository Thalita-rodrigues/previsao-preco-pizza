import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression   

df= pd.read_csv('pizzas.csv')

model=LinearRegression()
x= df[['diametro']]
y= df[['preco']]



st.title('🍕Previsão de Preço de Pizzas')
st.divider()
diametro=st.number_input('Digite o diâmetro da pizza', min_value=0, max_value=100, value=30, step=1, key='diametro')

if st.button('Prever Preço'):
    model.fit(x,y)
    preco= model.predict([[diametro]])
    st.write(f'O preço previsto para uma pizza de {diametro} cm é R$ {preco[0][0]:.2f}')