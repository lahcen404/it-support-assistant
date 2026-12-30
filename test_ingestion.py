from app.rag.ingestion import process_pdf

print("Starting PDF ingestion...")

chunks = process_pdf("data/handbook.pdf")

print("\nPDF ingestion completed!")

print("Total final chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content)

print("\nFirst chunk metadata:")
print(chunks[0].metadata)

print("\nLargest chunk:")
print(max(len(chunk.page_content) for chunk in chunks))