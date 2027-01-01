from app.rag.ingestion import create_embeddings

print("Loading embedding model...")

embeddings = create_embeddings()

text = "How can I troubleshoot a computer that won't start?"

vector = embeddings.embed_query(text)

print("Embedding created successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])