import streamlit as st
import pandas as pd

st.set_page_config(page_title="Suivi de Budget", layout="wide")

st.title("📊 Suivi de Budget - Prototype (manuel/robuste)")

uploaded_file = st.file_uploader("Importer un fichier bancaire (CSV ou texte)", type=["csv", "txt"])

if uploaded_file:
    # Lire brut en bytes → décoder ensuite
    raw_bytes = uploaded_file.read()

    # Choix de l’encodage par l’utilisateur
    encodage = st.selectbox("Choisir l’encodage", ["utf-8", "latin1", "ISO-8859-1"])
    try:
        raw_text = raw_bytes.decode(encodage)
    except Exception as e:
        st.error(f"Impossible de décoder le fichier avec {encodage} : {e}")
        st.stop()

    # Aperçu brut
    st.text_area("Aperçu brut du fichier", raw_text[:1000], height=200)

    # Choix du séparateur
    separateur = st.selectbox("Choisir le séparateur", [";", ",", "\t", "|", " "], index=0)

    # Option : première ligne contient les en-têtes ?
    header_option = st.radio("Première ligne contient les en-têtes ?", ["Oui", "Non"], index=0)
    header = 0 if header_option == "Oui" else None

    try:
        from io import StringIO
        df = pd.read_csv(StringIO(raw_text), sep=separateur, header=header)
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

    except Exception as e:
        st.error(f"⚠️ Erreur de parsing Pandas : {e}")
