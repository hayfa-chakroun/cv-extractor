import streamlit as st
import requests
import json

BACKEND_URL = "http://localhost:8000/api/v1/upload-cv"

st.set_page_config(page_title="CV Extractor", layout="centered")

st.title("📄 Extraction automatique de CV")

uploaded_file = st.file_uploader(
    "Uploader un CV (PDF ou DOCX)",
    type=["pdf", "docx"]
)

if uploaded_file:
    if st.button("Analyser le CV"):
        with st.spinner("Analyse en cours..."):
            response = requests.post(
                BACKEND_URL,
                files={"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            )

        if response.status_code == 200:
            st.session_state["data"] = response.json()
            st.success("Extraction terminée")
        else:
            st.error("Erreur lors de l'analyse")

if "data" in st.session_state:
    st.subheader("✏️ Résultat modifiable")

    data = st.session_state["data"]

    first_name = st.text_input("Prénom", data.get("first_name", ""))
    last_name = st.text_input("Nom", data.get("last_name", ""))
    email = st.text_input("Email", data.get("email", ""))
    phone = st.text_input("Téléphone", data.get("phone", ""))
    degree = st.text_input("Diplôme", data.get("degree", ""))

    final_data = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "degree": degree
    }

    st.download_button(
        "📥 Télécharger en JSON",
        data=json.dumps(final_data, indent=2),
        file_name="cv_extracted.json",
        mime="application/json"
    )
