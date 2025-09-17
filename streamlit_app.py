import streamlit as st
import pandas as pd

st.set_page_config(page_title="Suivi de Budget", layout="wide")

st.title("📊 Suivi de Budget - Prototype (robuste)")

uploaded_file = st.file_uploader("Importer un fichier bancaire (CSV)", type="csv")

def lire_csv_sans_erreur(fichier):
    # Essayer encodages + séparateurs courants
    encodages = ["utf-8", "latin1"]
    separateurs = [";", ",", "\t"]

    for enc in encodages:
        for sep in separateurs:
            try:
                df = pd.read_csv(fichier, encoding=enc, sep=sep)
                return df
            except Exception:
                continue
    return None

if uploaded_file:
    df = lire_csv_sans_erreur(uploaded_file)

    if df is None:
        st.error("⚠️ Impossible de lire le fichier automatiquement. "
                 "Merci de vérifier l’encodage ou le séparateur.")
    else:
        st.success("✅ Fichier chargé avec succès !")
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
