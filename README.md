# RAG FastAPI Application

## Setup

```bash
git clone <repo>
cd rag-fastapi
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python app/ingest.py
uvicorn app.main:app --reload