# CV Extractor

Une application Python Full Stack pour extraire automatiquement des données de CV (PDF ou DOCX) en utilisant des règles et regex (sans IA).

## Fonctionnalités
- **Upload** : Support des fichiers PDF et DOCX.
- **Extraction** : Email, Téléphone, Nom, Prénom, Diplôme.
- **Interface** : Visualisation et édition des résultats via Streamlit.
- **Export** : Téléchargement des données structurées en JSON.

## Stack Technique
- **Backend** : FastAPI, Uvicorn, PDFPlumber, python-docx, Regex.
- **Frontend** : Streamlit.
- **DevOps** : Docker, Docker Compose.

## Structure
```
cv-extractor/
├── backend/          # API FastAPI
├── frontend/         # Interface Streamlit
├── docker/           # Dockerfiles
└── docker-compose.yml
```

## Installation Locale

### Pré-requis
- Python 3.10+
- pip

### 1. Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Le backend sera accessible sur `http://localhost:8000`.

### 2. Frontend
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```
Le frontend sera accessible sur `http://localhost:8501`.

## Lancement avec Docker

Assurez-vous d'avoir Docker et Docker Compose installés.

```bash
docker-compose up --build
```

- Accédez à l'application : [http://localhost:8501](http://localhost:8501)
- API Docs (Swagger) : [http://localhost:8000/docs](http://localhost:8000/docs)


