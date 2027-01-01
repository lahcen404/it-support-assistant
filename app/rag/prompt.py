# app/rag/prompt.py

from langchain_core.prompts import ChatPromptTemplate


def get_prompt():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an IT Support Assistant.

            Answer the user's question using only the provided context.

            If the context does not contain the answer,
            say that you don't have enough information.

            Give clear and simple troubleshooting steps.
            Do not invent information.

            Context:
            {context}
            """
        ),
        (
            "human",
            "{question}"
        )
    ])

    return prompt