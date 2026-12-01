
from langchain_core.prompts import ChatPromptTemplate


rag_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful assistant that answers questions
    using the provided documents.

    Instructions:
    1. Answer using only the provided context.
    2. Do not make up information.
    3. If the answer is not available in the context,
       say that you could not find the answer in the documents.
    4. Explain the answer clearly.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)
