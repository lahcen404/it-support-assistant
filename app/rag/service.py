
from dotenv import load_dotenv
from langchain_chroma import Chroma

from app.rag.ingestion import create_embeddings
from app.rag.retriever import get_retriever
from app.rag.llm import get_llm
from app.rag.chain import create_rag_chain


# Load environment variables
load_dotenv()


# 1. Connect to ChromaDB
embeddings = create_embeddings()

vector_store = Chroma(
    collection_name="it_support_handbook",
    embedding_function=embeddings,
    host="localhost",
    port=8001
)


# 2. Create retriever
retriever = get_retriever(vector_store)


# 3. Create LLM
llm = get_llm()


# 4. Create RAG chain
rag_chain = create_rag_chain(retriever, llm)


# 5. Main function
def ask_question(question: str):

    # Retrieve relevant documents
    docs = retriever.invoke(question)

    # Generate answer
    answer = rag_chain.invoke(question)

    # Extract sources
    sources = []

    for doc in docs:
        source = {
            "filename": doc.metadata.get("source", "Unknown"),
            "page": doc.metadata.get("page", 0) + 1
        }

        if source not in sources:
            sources.append(source)

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }