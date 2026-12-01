from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path: str):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Expected a PDF file.")
    

    loader = PyPDFLoader(str(path))

    documents = loader.load()

    return documents


if __name__ == "__main__":

    documents = load_pdf("/home/kiran/Documents/BITS Pilani University Mail - Your Order at BIRLA INSTITUTE OF TECHNOLOGY AND SCIENCE is successful.pdf")

    print("Total pages:", len(documents))

    print("\nFirst page content:")
    print(documents[0].page_content[:500])

    print("\nFirst page metadata:")
    print(documents[0].metadata)