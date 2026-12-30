
from app.rag.ingestion import load_pdf
from app.rag.ingestion import load_pdf, clean_text, clean_documents

print("1. Starting PDF loading...")

documents = load_pdf("data/handbook.pdf")

print("2. PDF loading completed!")

print("Total documents:", len(documents))

print("\nFirst document:")
print(documents[0].page_content[:1000])

print("\nMetadata:")
print(documents[0].metadata)


print("\n--- DOCUMENT INSPECTION ---")

for i, doc in enumerate(documents[:5]):
    print(f"\nPage {i + 1}")
    print("Characters:", len(doc.page_content))
    print("Empty page:", not doc.page_content.strip())
    print("Content preview:", repr(doc.page_content[:200]))


## cleaning Document text

print("\n--- CLEANING TEST ---")

original_text = documents[0].page_content
cleaned_text = clean_text(original_text)

print("BEFORE:")
print(repr(original_text))

print("\nAFTER:")
print(repr(cleaned_text))


### cleaning all documents
print("\n--- CLEAN DOCUMENTS TEST ---")

cleaned_documents = clean_documents(documents)

print("Documents before cleaning:", len(documents))
print("Documents after cleaning:", len(cleaned_documents))

print("\nFirst cleaned document:")
print(cleaned_documents[0].page_content)

print("\nFirst document metadata:")
print(cleaned_documents[0].metadata)