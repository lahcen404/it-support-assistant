
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from app.rag.prompt import get_prompt


def format_docs(docs):
    formatted_docs = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", 0) + 1

        content = f"""
Source: {source}
Page: {page}

Content:
{doc.page_content}
"""

        formatted_docs.append(content)

    return "\n\n".join(formatted_docs)

def create_rag_chain(retriever, llm):

    prompt = get_prompt()

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain