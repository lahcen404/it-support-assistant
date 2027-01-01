from app.rag.ingestion import create_embeddings
from app.rag.retriever import get_retriever
from langchain_chroma import Chroma

embeddings = create_embeddings()

vector_store = Chroma(
    collection_name="it_support_handbook",
    embedding_function=embeddings,
    host="localhost",
    port=8001
)

retriever = get_retriever(vector_store)

question = "How can I troubleshoot a computer that won't start?"

results = retriever.invoke(question)

print("Retrieved chunks:", len(results))

for i, doc in enumerate(results, start=1):
    print(f"\n--- Result {i} ---")
    print(doc.page_content)
    print("Page:", doc.metadata.get("page", "Unknown"))