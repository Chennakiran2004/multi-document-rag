from src.vectorstore.chroma_store import load_vector_store

def get_retriever():
    
    vector_store = load_vector_store()

    retriever = vector_store.as_retriever(
        search_type = "mmr",
        search_kwargs={
            "k": 3,
            "fetch_k" : 10,
            "lambda_mult" : 0.5    
        }
    )

    return retriever

