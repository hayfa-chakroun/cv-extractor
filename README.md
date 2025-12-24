# CV Extractor

## Description
CV Extractor est une application Python permettant d’extraire automatiquement depuis un CV (PDF ou DOCX) les informations suivantes :  

- Prénom et Nom  
- Email  
- Téléphone  
- Diplôme principal  

Le projet est développé **sans IA**, uniquement avec des règles et regex.

---

## Structure du projet

cv-extractor/
├─ backend/
│ ├─ main.py
│ ├─ requirements.txt
│ ├─ services/
│ │ ├─ pdf_parser.py
│ │ ├─ docx_parser.py
│ │ └─ extractor.py
│ └─ models/
│ └─ cv_result.py
├─ frontend/
│ ├─ app.py
│ └─ requirements.txt
├─ docker/
│ ├─ Dockerfile.backend
│ ├─ Dockerfile.frontend
│ └─ docker-compose.yml
└─ README.md

### Backend
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
Frontend

cd frontend
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
Utilisation
Ouvrir Streamlit : http://localhost:8501

Upload d’un CV PDF ou DOCX

Cliquer sur “Analyser le CV”

Modifier les champs si nécessaire

Télécharger le résultat en JSON

API Backend
Endpoint : POST /api/v1/upload-cv

Entrée : fichier PDF ou DOCX (multipart/form-data)

Exemple de réponse JSON :

json
{
  "first_name": "Hayfa",
  "last_name": "Chakroun",
  "email": "chakrounhayfa9@gmail.com",
  "phone": "+33 6 12 34 56 78",
  "degree": "Ingénieur "
}
Tests

cd backend
pytest -v
Auteur
Hayfa Chakroun

Projet réalisé pour un exercice technique.