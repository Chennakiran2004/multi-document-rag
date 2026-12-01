from src.embeddings.openai_embeddings import get_embeddings


embeddings = get_embeddings()

vector = embeddings.embed_query(
    "What is machine learning?"
)

print("Embedding dimensions:", len(vector))
print("First 10 values:", vector[:10])