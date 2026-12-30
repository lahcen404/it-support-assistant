
from app.rag.ingestion import load_pdf

print("1. Starting PDF loading...")

documents = load_pdf("data/handbook.pdf")

print("2. PDF loading completed!")

print("Total documents:", len(documents))

print("\nFirst document:")
print(documents[0].page_content[:1000])

print("\nMetadata:")
print(documents[0].metadata)
