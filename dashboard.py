import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuration
st.set_page_config(layout="wide")

st.title("📊 Analyse des performances e-commerce")
st.write("Objectif : optimiser les ventes et identifier les leviers de croissance")

# -------------------------
# Chargement & nettoyage
# -------------------------
df = pd.read_csv("data.csv")

df = df.dropna(subset=["CustomerID"])
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["CA"] = df["Quantity"] * df["UnitPrice"]

# -------------------------
# FILTRES
# -------------------------
st.sidebar.header("Filtres")

# Filtre pays
pays = st.sidebar.multiselect(
    "Choisir un pays",
    options=df["Country"].unique(),
    default=df["Country"].unique()
)

# Filtre date
st.sidebar.subheader("Filtre date")

date_min = df["InvoiceDate"].min()
date_max = df["InvoiceDate"].max()

date_selection = st.sidebar.date_input(
    "Choisir une période",
    [date_min, date_max]
)

# Application des filtres
df = df[
    (df["Country"].isin(pays)) &
    (df["InvoiceDate"] >= pd.to_datetime(date_selection[0])) &
    (df["InvoiceDate"] <= pd.to_datetime(date_selection[1]))
]

# -------------------------
# SÉCURITÉ DATAFRAME VIDE
# -------------------------
if df.empty:
    st.error("Aucune donnée disponible avec les filtres sélectionnés.")
    st.stop()

# -------------------------
# KPI
# -------------------------
st.subheader("KPI")

ca_total = df["CA"].sum()
nb_commandes = df["InvoiceNo"].nunique()
nb_clients = df["CustomerID"].nunique()
panier_moyen = ca_total / nb_commandes if nb_commandes != 0 else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("CA total", f"{ca_total:.2f}")
col2.metric("Commandes", nb_commandes)
col3.metric("Clients", nb_clients)
col4.metric("Panier moyen", f"{panier_moyen:.2f}")

st.markdown("---")

# -------------------------
# PRODUITS
# -------------------------
st.subheader("Top produits")
top_produits = df.groupby("Description")["CA"].sum().sort_values(ascending=False).head(10)

if not top_produits.empty:
    fig1, ax1 = plt.subplots()
    top_produits.plot(kind="bar", ax=ax1)
    plt.xticks(rotation=90)
    st.pyplot(fig1)
else:
    st.warning("Pas de données produits disponibles.")

# Produits les plus vendus
st.subheader("Produits les plus vendus")

top_quantite = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)

if not top_quantite.empty:
    fig2, ax2 = plt.subplots()
    top_quantite.plot(kind="bar", ax=ax2)
    plt.xticks(rotation=90)
    st.pyplot(fig2)
else:
    st.warning("Pas de données de ventes disponibles.")

st.markdown("---")

# -------------------------
# CLIENTS
# -------------------------
st.subheader("Top clients")

top_clients = df.groupby("CustomerID")["CA"].sum().sort_values(ascending=False).head(10)

if not top_clients.empty:
    fig3, ax3 = plt.subplots()
    top_clients.plot(kind="bar", ax=ax3)
    plt.xticks(rotation=45)
    st.pyplot(fig3)
else:
    st.warning("Pas de données clients disponibles.")

st.markdown("---")

# -------------------------
# PAYS
# -------------------------
st.subheader("CA par pays")

ca_pays = df.groupby("Country")["CA"].sum().sort_values(ascending=False).head(10)

if not ca_pays.empty:
    fig4, ax4 = plt.subplots()
    ca_pays.plot(kind="bar", ax=ax4)
    plt.xticks(rotation=45)
    st.pyplot(fig4)
else:
    st.warning("Pas de données géographiques disponibles.")

st.markdown("---")

# -------------------------
# TEMPS
# -------------------------
st.subheader("Évolution du CA")

df["mois"] = df["InvoiceDate"].dt.to_period("M")

ca_mensuel = df.groupby("mois")["CA"].sum().sort_index()

if not ca_mensuel.empty:
    fig5, ax5 = plt.subplots()
    ca_mensuel.plot(kind="line", ax=ax5)
    st.pyplot(fig5)
else:
    st.warning("Pas de données temporelles disponibles.")

st.markdown("---")

# -------------------------
# INSIGHTS
# -------------------------
st.subheader("Insights")

if not ca_pays.empty:
    top_pays_name = ca_pays.idxmax()
    st.write(f"Le pays générant le plus de chiffre d'affaires est : {top_pays_name}")

st.write("Les ventes sont concentrées sur certains produits et clients.")
st.write("Il est recommandé de se concentrer sur les éléments les plus rentables.")
st.write("L'analyse temporelle permet d'optimiser les périodes de vente.")