import streamlit as st
import seaborn as sns
import plotly.express as px

# Configuration de la page
st.set_page_config(
    page_title="Analyse des pingouins",
    layout="wide"
)

st.title("🐧 Analyse de la longueur des nageoires des pingouins")

# Chargement des données
df = sns.load_dataset("penguins")

# Menu déroulant
especes = ["Toutes les espèces"] + sorted(df["species"].dropna().unique().tolist())

espece_selectionnee = st.selectbox(
    "Sélectionner une espèce :",
    options=especes
)

# Filtrage des données
if espece_selectionnee == "Toutes les espèces":
    donnees = df
else:
    donnees = df[df["species"] == espece_selectionnee]

# Création du boxplot Plotly
fig = px.box(
    donnees,
    x="species",
    y="flipper_length_mm",
    color="species",
    points="outliers",
    title="Distribution de la longueur des nageoires",
    labels={
        "species": "Espèce",
        "flipper_length_mm": "Longueur des nageoires (mm)"
    }
)

# Personnalisation du graphique
fig.update_layout(
    template="plotly_white",
    showlegend=False,
    height=500,
    xaxis_title="Espèce",
    yaxis_title="Longueur des nageoires (mm)"
)

# Affichage du graphique
st.plotly_chart(fig, use_container_width=True)

# Statistiques descriptives
st.subheader("Statistiques descriptives")

st.dataframe(
    donnees.groupby("species")["flipper_length_mm"].describe().round(2),
    use_container_width=True
)