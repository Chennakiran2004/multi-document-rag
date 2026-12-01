
from langchain_openai import ChatOpenAI

from src.retrievers.document_retriever import get_retriever
from src.prompts.rag_prompt import rag_prompt

from pathlib import Path


def create_rag_chain():

    retriever = get_retriever()

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    def format_documents(documents):

        return "\n\n".join(
            document.page_content
            for document in documents
        )

    def format_sources(documents):

        sources = []
        seen_sources = set()

        for document in documents:
            source_path = document.metadata.get("source")

            source_name = Path(source_path).name if source_path else "Unknown"

            page = document.metadata.get("page")

            page_number = page + 1 if isinstance(page, int) else "Unknown"

            source_key = (source_name, page_number)

            if source_key not in seen_sources:
                seen_sources.add(source_key)

                sources.append({
                    "source" : source_name,
                    "page" : page_number
                })

        return sources

    def generate_answer(inputs):

        question = inputs["question"]

        documents = retriever.invoke(question)

        context = format_documents(documents)

        prompt_value = rag_prompt.invoke({
            "context": context,
            "question": question
        })

        response = llm.invoke(prompt_value)

        return {
            "answer": response.content,
            # "sources": [
            #     {
            #         "source": document.metadata.get("source"),
            #         "page": document.metadata.get("page")
            #     }
            #     for document in documents
            # ]
            "sources" : format_sources(documents)
        }

    return generate_answer
