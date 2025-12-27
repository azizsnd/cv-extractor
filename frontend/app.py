import streamlit as st
import requests
import json

import os

# Configuration
API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1/upload-cv")

st.set_page_config(page_title="CV Extractor")

def main():
    st.title("CV Extractor")
    
    if "cv_data" not in st.session_state:
        st.session_state.cv_data = None

    if st.session_state.cv_data is None:
        st.header("Upload your CV")
        uploaded_file = st.file_uploader("Choose a PDF or DOCX file", type=["pdf", "docx"])
        
        if uploaded_file is not None:
            if st.button("Analyser le CV"):
                with st.spinner("Analyse en cours..."):
                    try:
                        files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                        
                        response = requests.post(API_URL, files=files) 
                        
                        if response.status_code == 200:
                            st.session_state.cv_data = response.json()
                            st.rerun() 
                        else:
                            st.error(f"Erreur lors de l'analyse: {response.text}")
                    except Exception as e:
                        st.error(f"Connection Error: {e}")
                        st.info("Ensure the Backend is running and accessible.")

    else:
        st.header("Résultat de l'extraction")
        
        data = st.session_state.cv_data
        
        with st.form("result_form"):
            col1, col2 = st.columns(2)
            
            first_name = col1.text_input("Prénom", value=data.get("first_name") or "")
            last_name = col2.text_input("Nom", value=data.get("last_name") or "")
            
            email = st.text_input("Email", value=data.get("email") or "")
            phone = st.text_input("Téléphone", value=data.get("phone") or "")
            degree = st.text_input("Diplôme", value=data.get("degree") or "")
            
            submitted = st.form_submit_button("Valider les modifications")
            
            if submitted:
                st.session_state.cv_data = {
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": email,
                    "phone": phone,
                    "degree": degree
                }
                st.success("Données mises à jour !")
        
        json_str = json.dumps(st.session_state.cv_data, indent=4)
        st.download_button(
            label="Télécharger en JSON",
            data=json_str,
            file_name="cv_result.json",
            mime="application/json"
        )
        
        if st.button("Analyser un autre CV"):
            st.session_state.cv_data = None
            st.rerun()

if __name__ == "__main__":
    main()
