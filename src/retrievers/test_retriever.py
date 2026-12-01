from src.retrievers.document_retriever import get_retriever


def main():

    retriever = get_retriever()

    question = "What are the advantages and disadvantages of machine learning?"

    results = retriever.invoke(question)

    print("\nQuestion:", question)

    print("\nRetrieved chunks:", len(results))

    for index, document in enumerate(results):

        print(f"\n{'=' * 60}")
        print(f"Chunk {index + 1}")
        print(f"{'=' * 60}")

        print("\nSource:", document.metadata.get("source"))
        print("Page:", document.metadata.get("page"))

        print("\nContent:")
        print(document.page_content)


if __name__ == "__main__":
    main()