from pathlib import Path


from langchain_community.document_loaders import (
    PyPDFLoader, TextLoader
)

def load_documents(directory : str):
    directory_path = Path(directory)

    if not directory_path.exists():
        raise FileNotFoundError(
            f"Directory not found : {directory}"
        )

    documents = []

    for file_path in directory_path.iterdir():
        if not file_path.is_file(): 
            continue

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())
        

        elif file_path.suffix.lower() == ".txt":

            loader = TextLoader(
                str(file_path),
                autodetect_encoding = True
            )

            documents.extend(loader.load())

    

    return documents


if __name__ == "__main__":

    documents = load_documents("data/documents")

    print("Total document pages/entries:", len(documents))

    for document in documents:

        print("\nSource:", document.metadata["source"])
        print("Content:", document.page_content[:200])
