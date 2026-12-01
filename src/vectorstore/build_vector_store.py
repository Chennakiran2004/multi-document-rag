
from src.loaders.document_loader import load_documents
from src.splitters.text_splitter import split_documents
from src.vectorstore.chroma_store import create_vector_store


def main():

    documents = load_documents("data/documents")

    print("Documents loaded:", len(documents))

    chunks = split_documents(documents)

    print("Chunks created:", len(chunks))

    vector_store = create_vector_store(chunks)

    print("Documents successfully stored in ChromaDB!")


if __name__ == "__main__":
    main()
