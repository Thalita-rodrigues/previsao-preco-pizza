import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

#Para personalizar o nome da guia do navegador e o ícone da página, você pode usar a função st.set_page_config() no início do seu código. 
st.set_page_config(page_title="Previsão de Preço de Pizzas", page_icon="🍕")

# (@algumacoisa) são decoradores que você pode utilizar para que os dados fiquem salvos em cache, ou seja, para que o código não precise ser executado novamente toda vez que a página for atualizada. Isso é especialmente útil para operações que levam tempo, como carregar dados ou treinar modelos de machine learning.
@st.cache_data
def carregar_dados():
    return pd.read_csv("pizzas.csv")

#@st.cache_resource faz o Streamlit guardar o modelo já treinado, assim ele não precisa treinar de novo toda vez que rodar o app.
@st.cache_resource
def treinar_modelo(df):

        modelo = LinearRegression()
        x = df[["diametro"]]
        y = df[["preco"]]
        modelo.fit(x, y) #fit é o método que treina o modelo de regressão linear
        return modelo

#aqui você chama a função de carregar dados com o dataframe e a função de treinar o modelo, passando o dataframe como argumento. Assim, você tem os dados carregados e o modelo treinado para usar na previsão do preço da pizza.
df = carregar_dados()
model = treinar_modelo(df)

x = df[["diametro"]]
y = df[["preco"]]

st.title("🍕 Previsão de Preço de Pizzas")
st.divider() #para criar uma linha divisória

#Aqui, você calcula o valor mínimo e máximo do diâmetro das pizzas presentes no conjunto de dados. Esses valores são usados para informar ao usuário a faixa recomendada para o diâmetro da pizza, ajudando a garantir que as previsões sejam feitas dentro do intervalo de dados que o modelo foi treinado.
diametro_min = int(df["diametro"].min())
diametro_max = int(df["diametro"].max())

diametro = st.number_input(
"Digite o diâmetro da pizza (cm)",
min_value=0,
max_value=100,
value=30, #valor padrão
step=1    #incremento de 1 em 1 no número input
)

#Aqui, você exibe uma legenda (caption) que informa ao usuário a faixa recomendada de diâmetro com base nos dados do conjunto de treinamento. Isso ajuda a orientar o usuário sobre os valores de diâmetro que são mais comuns no conjunto de dados e, portanto, onde o modelo é mais confiável para fazer previsões.
st.caption(f"Faixa recomendada pelos dados: {diametro_min} a {diametro_max} cm")

if diametro < diametro_min or diametro > diametro_max:
    st.warning("Você está fora da faixa de treino. A previsão pode ser menos confiável.")


if st.button("Prever Preço"):
    preco = model.predict([[diametro]])
    st.success(f"Preço previsto para {diametro} cm: R$ {preco[0][0]:.2f}")

#aqui você cria uma seção para mostrar os dados reais e a linha aprendida pelo modelo. Primeiro, você faz uma cópia do DataFrame original e adiciona uma nova coluna "preco_previsto" que contém as previsões do modelo para cada diâmetro presente no conjunto de dados. Em seguida, você exibe um gráfico de dispersão (scatter plot) dos pontos reais (diâmetro x preço) e um gráfico de linha (line chart) da linha prevista pelo modelo (diâmetro x preço previsto). Isso permite comparar visualmente os dados reais com as previsões do modelo.
st.subheader("Dados reais x linha aprendida pelo modelo")
df_plot = df.copy()
df_plot["preco_previsto"] = model.predict(df[["diametro"]])

st.write("Pontos reais")
st.scatter_chart(df, x="diametro", y="preco")

st.write("Linha prevista pelo modelo")
st.line_chart(df_plot, x="diametro", y="preco_previsto")

st.subheader("Informações do modelo")
coef = model.coef_[0][0]
intercepto = model.intercept_[0]
r2 = model.score(x, y)

#Aqui, você cria três colunas usando st.columns(3) para exibir as métricas do modelo de forma organizada. Em cada coluna, você usa st.metric() para mostrar o coeficiente (coef), o intercepto (intercepto) e o R² (r2) do modelo, formatando os valores para duas casas decimais. Isso fornece ao usuário informações importantes sobre a performance e os parâmetros do modelo de regressão linear.
col1, col2, col3 = st.columns(3)
col1.metric("Coeficiente", f"{coef:.2f}")
col2.metric("Intercepto", f"{intercepto:.2f}")
col3.metric("R²", f"{r2:.4f}")


#São os três parâmetros que descrevem o comportamento do modelo de regressão linear. Veja na fórmula que o seu modelo aprende:
#preco=coef×diametro+intercepto


#Coeficiente (coef)
#Quanto o preço sobe a cada 1 cm a mais de diâmetro.
#Com os dados do pizzas.csv, o valor é 2.5, ou seja: cada centímetro a mais na pizza acrescenta R$ 2,50 no preço.

#Intercepto (intercepto)
#É o valor de partida da reta, quando o diâmetro é zero.
#Não tem significado físico real aqui (pizza de 0 cm não existe), mas é um número matemático necessário para a reta ficar no lugar certo.

#R² (R quadrado)
#Mede o quão bem o modelo explica os dados reais. Vai de 0 a 1:

#1.0 = modelo perfeito, acerta tudo
#0.0 = modelo inútil, não explica nada
#Com seus dados atuais o valor é 1.0 porque os dados do CSV são perfeitamente lineares
