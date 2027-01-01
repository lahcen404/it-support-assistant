
from app.rag.ingestion import load_pdf
from app.rag.ingestion import (
    load_pdf,
    clean_text,
    clean_documents,
    split_documents
)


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

# Chunking

print("\n--- CHUNKING TEST ---")

chunks = split_documents(cleaned_documents)

print("Documents:", len(cleaned_documents))
print("Chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content)

print("\nFirst chunk metadata:")
print(chunks[0].metadata)

print("\nFirst chunk characters:")
print(len(chunks[0].page_content))

# verify our chunks print("\n--- CHUNK VALIDATION ---")

chunk_sizes = [len(chunk.page_content) for chunk in chunks]

print("Total chunks:", len(chunks))
print("Smallest chunk:", min(chunk_sizes))
print("Largest chunk:", max(chunk_sizes))
print("Average chunk size:", sum(chunk_sizes) // len(chunk_sizes))

print(
    "All chunks within 1000 characters:",
    all(size <= 1000 for size in chunk_sizes)
)

print(
    "First chunk has page metadata:",
    "page" in chunks[0].metadata
)

print("\n--- SMALLEST CHUNKS ---")

sorted_chunks = sorted(chunks, key=lambda chunk: len(chunk.page_content))

for chunk in sorted_chunks[:10]:
    print("\nCharacters:", len(chunk.page_content))
    print("Content:", repr(chunk.page_content))
    print("Page:", chunk.metadata.get("page"))


    print("\n--- SHORT CHUNKS ANALYSIS ---")

short_chunks = [
    chunk for chunk in chunks
    if len(chunk.page_content.strip()) < 100
]

print("Total short chunks:", len(short_chunks))
print("Percentage:", round(len(short_chunks) / len(chunks) * 100, 2), "%")

for chunk in short_chunks:
    print(
        f"Page {chunk.metadata.get('page')}: "
        f"{repr(chunk.page_content)}"
    )


    # test filtering

    from app.rag.ingestion import (
    load_pdf,
    clean_text,
    clean_documents,
    split_documents,
    filter_chunks
)
    print("\n--- FILTERING TEST ---")

filtered_chunks = filter_chunks(chunks)

print("Chunks before filtering:", len(chunks))
print("Chunks after filtering:", len(filtered_chunks))
print("Removed chunks:", len(chunks) - len(filtered_chunks))