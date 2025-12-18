import streamlit as st
import pandas as pd
import plotly.express as px

# Chargement des données
@st.cache_data
def load_data():
    df = pd.read_csv("zomato.csv")
    return df

df = load_data()

st.title("Analyse exploratoire des restaurants de Bangalore")

# Sidebar – filtres
st.sidebar.header("Filtres")

online = st.sidebar.selectbox(
    "Commande en ligne",
    ["Tous", "Yes", "No"]
)

if online != "Tous":
    df = df[df["online_order"] == online]

# Nettoyage léger
df["rate_clean"] = (
    df["rate"]
    .astype(str)
    .str.replace("/5", "", regex=False)
)
df["rate_clean"] = pd.to_numeric(df["rate_clean"], errors="coerce")

df["cost_clean"] = (
    df["approx_cost(for two people)"]
    .astype(str)
    .str.replace(",", "", regex=False)
)
df["cost_clean"] = pd.to_numeric(df["cost_clean"], errors="coerce")

# KPI simples
st.metric("Restaurants", len(df))
st.metric("Note moyenne", round(df["rate_clean"].mean(), 2))
st.metric("Votes moyens", int(df["votes"].mean()))

# Graphique 1 – Popularité vs Note
fig1 = px.scatter(
    df,
    x="votes",
    y="rate_clean",
    color="online_order",
    title="Popularité vs Note",
    opacity=0.5
)
st.plotly_chart(fig1, use_container_width=True)

# Graphique 2 – Coût vs Popularité
fig2 = px.scatter(
    df,
    x="cost_clean",
    y="votes",
    color="online_order",
    title="Coût moyen vs Popularité",
    opacity=0.5
)
st.plotly_chart(fig2, use_container_width=True)
