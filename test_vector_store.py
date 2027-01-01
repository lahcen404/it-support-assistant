from app.rag.ingestion import (
    process_pdf,
    create_embeddings,
    create_vector_store
)

print("Processing PDF...")
chunks = process_pdf("data/handbook.pdf")

print("Loading embedding model...")
embeddings = create_embeddings()

print("Connecting to ChromaDB...")
vector_store = create_vector_store(chunks, embeddings)

print("Documents stored successfully!")

print("Collection count:", vector_store._collection.count())