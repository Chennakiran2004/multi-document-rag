from src.loaders.document_loader import load_documents
from src.splitters.text_splitter import split_documents


documents = load_documents("data/documents")

chunks = split_documents(documents)

print("Total documents:", len(documents))
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks[:5]):

    print(f"\nChunk {index + 1}")
    print("Source:", chunk.metadata["source"])
    print("Content:", chunk.page_content)