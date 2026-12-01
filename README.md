# Multi-document RAG

Document question answering with the existing LangChain RAG pipeline, a FastAPI REST API, and a React frontend.

## Run the API

From the project root, activate the existing virtual environment and start FastAPI:

```bash
source venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```

The API is available at `http://localhost:8000`; interactive API docs are at `http://localhost:8000/docs`. The OpenAI API key must be available to the backend through `.env` as it is for the existing embeddings and model code.

## Run the React frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. Set `VITE_API_URL` if the API is hosted somewhere other than `http://localhost:8000/api`.

## REST endpoints

- `GET /api/health` — API health
- `GET /api/documents` — PDFs in the document library
- `POST /api/documents` — upload and index one PDF (`multipart/form-data`, field `file`)
- `POST /api/query` — ask a question (`{"question":"..."}`)

Uploaded PDFs are stored in `data/documents` and indexed in the configured `chroma_db` collection.
