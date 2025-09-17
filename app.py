import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuration de la page
st.set_page_config(page_title="Suivi de Budget", layout="wide")

st.title("📊 Suivi de Budget - Prototype")

# Upload fichier CSV
uploaded_file = st.file_uploader("Importer un fichier bancaire (CSV)", type="csv")

if uploaded_file:
    # Lecture du CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("Aperçu des transactions")
    st.dataframe(df.head(20))

    # Détection colonnes
    colonnes_num = df.select_dtypes(include="number").columns.tolist()
    colonnes_text = df.select_dtypes(include="object").columns.tolist()

    # Choix de la colonne Montant
    montant_col = st.selectbox("Choisir la colonne Montant", colonnes_num)

    # Choix de la colonne Catégorie (optionnel)
    categorie_col = None
    if len(colonnes_text) > 0:
        categorie_col = st.selectbox("Choisir une colonne Catégorie (optionnel)", ["(Aucune)"] + colonnes_text)
        if categorie_col == "(Aucune)":
            categorie_col = None

    # Graphiques
    if montant_col:
        if categorie_col:
            st.subheader("Répartition des montants par catégorie")
            fig, ax = plt.subplots()
            df.groupby(categorie_col)[montant_col].sum().plot(kind="pie", ax=ax, autopct='%1.1f%%')
            ax.set_ylabel("")
            st.pyplot(fig)
        else:
            st.subheader("Évolution des montants (ordre du fichier)")
            st.line_chart(df[montant_col])
