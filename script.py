import streamlit as st

# 1. Configuration de la page
st.set_page_config(
    page_title="Calculateur de Taille | Hidden Store",
    page_icon="👕",
    layout="centered"
)

# 2. En-tête de la marque
st.title("👕 Calculateur de Taille Intelligent - Hidden Store")
st.write(
    "Bienvenue ! Pour éviter les retours et garantir une coupe parfaite, veuillez saisir votre taille et votre poids précis ci-dessous.")

st.markdown("---")

# 3. Section des mesures du client
st.subheader("📊 Entrez vos mesures :")

weight = st.number_input(
    label="Votre poids actuel (en kg) :",
    min_value=40.0, max_value=150.0, value=75.0, step=0.5
)

height = st.number_input(
    label="Votre taille totale (en cm) :",
    min_value=130, max_value=210, value=175, step=1
)

st.markdown("---")

# 4. Logique de calcul de la taille (Spécifications 100% Premium Cotton)
if st.button("🔍 Calculer ma taille maintenant"):

    if weight <= 70 and height <= 175:
        size_result = "Medium (M)"
        advice = "Cette taille vous offrira un look élégant et bien ajusté pour une morphologie mince ou moyenne."
    elif (70 < weight <= 82) and (170 < height <= 182):
        size_result = "Large (L)"
        advice = "Une coupe Regular parfaite qui offre un confort optimal au niveau des épaules et de la poitrine."
    elif (82 < weight <= 95) and (175 < height <= 190):
        size_result = "X-Large (XL)"
        advice = "Un excellent choix pour plus d'espace sans perdre la structure nette et premium du tissu."
    else:
        size_result = "XX-Large (XXL)"
        advice = "La coupe idéale pour un confort maximal, assurant une sensation de détente absolue pour nos vêtements 100% pur coton."

    # 5. Affichage du résultat
    st.success(f"🎯 Votre taille recommandée est : **{size_result}**")
    st.info(f"💡 **Conseil Bivalent :** {advice}")