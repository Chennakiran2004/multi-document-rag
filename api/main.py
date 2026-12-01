from pathlib import Path
from shutil import copyfileobj
from typing import Any
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.chains.rag_chain import create_rag_chain
from src.loaders.pdf_loader import load_pdf
from src.splitters.text_splitter import split_documents
from src.vectorstore.chroma_store import load_vector_store


ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS_DIR = ROOT / "data" / "documents"
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Document RAG API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/documents")
def list_documents() -> dict[str, list[dict[str, Any]]]:
    documents = [
        {"name": path.name, "size": path.stat().st_size}
        for path in sorted(DOCUMENTS_DIR.iterdir())
        if path.is_file() and path.suffix.lower() == ".pdf"
    ]
    return {"documents": documents}


@app.post("/api/documents", status_code=201)
def upload_document(file: UploadFile = File(...)) -> dict[str, Any]:
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=415, detail="Upload a PDF file.")

    safe_name = Path(file.filename).name
    destination = DOCUMENTS_DIR / f"{uuid4().hex}_{safe_name}"
    try:
        with destination.open("wb") as output:
            copyfileobj(file.file, output)
        pages = load_pdf(str(destination))
        chunks = split_documents(pages)
        load_vector_store().add_documents(chunks)
    except Exception as exc:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail=f"Could not index PDF: {exc}") from exc
    finally:
        file.file.close()

    return {"name": destination.name, "pages": len(pages), "chunks": len(chunks)}


@app.post("/api/query")
def query_documents(request: QuestionRequest) -> dict[str, Any]:
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=422, detail="Question cannot be blank.")
    try:
        return create_rag_chain()({"question": question})
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Could not answer question: {exc}") from exc
