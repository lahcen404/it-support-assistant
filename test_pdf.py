
from app.rag.ingestion import load_pdf

documents = load_pdf("data/handbook.pdf")

print("Total documents:", len(documents))

print("\nFirst document:")
print(documents[0].page_content[:1000])

print("\nMetadata:")
print(documents[0].metadata)
