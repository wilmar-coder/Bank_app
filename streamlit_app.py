import streamlit as st
import pandas as pd

st.set_page_config(page_title="Suivi de Budget", layout="wide")

st.title("📊 Suivi de Budget - Prototype (version légère)")

uploaded_file = st.file_uploader("Importer un fichier bancaire (CSV)", type="csv")

if uploaded_file:
    # Tentative de lecture du CSV avec différents encodages
    try:
        df = pd.read_csv(uploaded_file, encoding="utf-8", sep=None, engine="python")
    except UnicodeDecodeError:
        df = pd.read_csv(uploaded_file, encoding="latin1", sep=None, engine="python")

    st.subheader("Aperçu des transactions")
    st.dataframe(df.head(20))

    # Colonnes numériques et textuelles
    colonnes_num = df.select_dtypes(include="number").columns.tolist()
    colonnes_text = df.select_dtypes(include="object").columns.tolist()

    montant_col = st.selectbox("Choisir la colonne Montant", colonnes_num)

    categorie_col = None
    if colonnes_text:
        categorie_col = st.selectbox("Choisir une colonne Catégorie (optionnel)", ["(Aucune)"] + colonnes_text)
        if categorie_col == "(Aucune)":
            categorie_col = None

    if montant_col:
        if categorie_col:
            st.subheader("📌 Répartition des montants par catégorie")
            df_grouped = df.groupby(categorie_col)[montant_col].sum().reset_index()
            st.bar_chart(df_grouped.set_index(categorie_col))
        else:
            st.subheader("📈 Évolution des montants (ordre du fichier)")
            st.line_chart(df[montant_col])
