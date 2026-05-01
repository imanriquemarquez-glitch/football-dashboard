import streamlit as st
import pandas as pd

st.set_page_config(page_title="🏆 Mundial", layout="centered")

st.title("🏆 Campeones del Mundo")

df = pd.read_csv("world_cup_champions.csv")

st.dataframe(df)

st.subheader("🏆 Ranking de países")
ranking = df["Champion"].value_counts()

st.bar_chart(ranking)
import streamlit as st
import pandas as pd

st.set_page_config(page_title="🏆 Mundial de Fútbol", layout="centered")

st.title("🏆 Campeones del Mundo")

df = pd.read_csv("world_cup_champions.csv")

st.dataframe(df)

st.subheader("🏆 Ranking de países")
ranking = df["Champion"].value_counts()

st.bar_chart(ranking)