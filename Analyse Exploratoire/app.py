import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path
pip install plotly

# ---- KaggleHub (pip install kagglehub) ----
try:
    import kagglehub
    HAS_KAGGLEHUB = True
except ImportError:
    HAS_KAGGLEHUB = False


# ---------- Helpers ----------
def clean_rate(x):
    """Convertit '4.1/5', 'NEW', '-' en float ou NaN."""
    if pd.isna(x):
        return np.nan
    x = str(x).strip()
    if x in ["NEW", "-", "nan", "None", ""]:
        return np.nan
    if "/" in x:
        x = x.split("/")[0].strip()
    try:
        return float(x)
    except ValueError:
        return np.nan


@st.cache_data
def load_data():
    """
    Télécharge le dataset depuis Kaggle (via kagglehub) et charge zomato.csv.
    """
    if not HAS_KAGGLEHUB:
        raise ImportError(
            "kagglehub n'est pas installé. Fais: pip install kagglehub"
        )

    # Téléchargement du dataset Kaggle (cache local automatique par kagglehub)
    dataset_path = kagglehub.dataset_download(
        "himanshupoddar/zomato-bangalore-restaurants"
    )

    # Chemin vers le CSV
    csv_path = Path(dataset_path) / "zomato.csv"

    # Sécurité : vérifier que le fichier existe
    if not csv_path.exists():
        raise FileNotFoundError(
            f"zomato.csv introuvable dans: {dataset_path}. "
            "Vérifie le nom du fichier dans le dataset."
        )

    return pd.read_csv(csv_path)


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoyage minimal pour l'app."""
    df = df.copy()

    # Nettoyage rate
    df["rate_clean"] = df["rate"].apply(clean_rate)

    # Nettoyage coût
    cost_col = "approx_cost(for two people)"
    df["cost_clean"] = (
        df[cost_col].astype(str)
        .str.replace(",", "", regex=False)
        .replace(["nan", "None", ""], np.nan)
    )
    df["cost_clean"] = pd.to_numeric(df["cost_clean"], errors="coerce")

    return df


# ---------- App ----------
st.set_page_config(page_title="Zomato Bangalore - EDA", layout="wide")
st.title("Analyse exploratoire — Restaurants de Bangalore (Zomato)")

# Charger + préparer
df = prepare(load_data())

# Sidebar filtres
st.sidebar.header("Filtres")

online = st.sidebar.selectbox("Commande en ligne", ["Tous", "Yes", "No"])
if online != "Tous":
    df = df[df["online_order"] == online]

# Filtre quartier (optionnel)
if "location" in df.columns:
    locations = ["Tous"] + sorted([x for x in df["location"].dropna().unique()])
    loc = st.sidebar.selectbox("Quartier (location)", locations)
    if loc != "Tous":
        df = df[df["location"] == loc]

# KPIs
c1, c2, c3 = st.columns(3)
c1.metric("Restaurants", len(df))
c2.metric("Note moyenne", round(df["rate_clean"].mean(skipna=True), 2))
c3.metric("Votes moyens", int(df["votes"].mean(skipna=True)))

st.divider()

# Graph 1 — Votes vs Note
st.subheader("Popularité vs Note")
fig1 = px.scatter(
    df.dropna(subset=["rate_clean"]),
    x="votes",
    y="rate_clean",
    color="online_order",
    title="Popularité (votes) vs Note",
    opacity=0.5
)
st.plotly_chart(fig1, use_container_width=True)

# Graph 2 — Coût vs Popularité
st.subheader("Coût moyen vs Popularité")
fig2 = px.scatter(
    df.dropna(subset=["cost_clean"]),
    x="cost_clean",
    y="votes",
    color="online_order",
    title="Coût (pour 2) vs Votes",
    opacity=0.5
)
st.plotly_chart(fig2, use_container_width=True)

