# test_rag.py

from dotenv import load_dotenv
from langchain_chroma import Chroma

from app.rag.ingestion import create_embeddings
from app.rag.retriever import get_retriever
from app.rag.llm import get_llm
from app.rag.chain import create_rag_chain


load_dotenv()

embeddings = create_embeddings()

vector_store = Chroma(
    collection_name="it_support_handbook",
    embedding_function=embeddings,
    host="localhost",
    port=8001
)

retriever = get_retriever(vector_store)

llm = get_llm()

rag_chain = create_rag_chain(retriever, llm)

question = "My computer won't turn on. What should I check?"

answer = rag_chain.invoke(question)

print("\nQuestion:", question)
print("\nAnswer:", answer)