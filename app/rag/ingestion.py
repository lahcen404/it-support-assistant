
from langchain_pymupdf4llm import PyMuPDF4LLMLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def load_pdf(file_path: str):
    loader = PyMuPDF4LLMLoader(
        file_path=file_path,
        mode="page",
        use_ocr=False
    )

    return loader.load()


## Cleaning Function

def clean_text(text: str) -> str:
    # Remove spaces at the beginning and end
    text = text.strip()

    # Remove excessive blank lines
    lines = [line.strip() for line in text.splitlines()]

    cleaned_lines = []
    previous_line_empty = False

    for line in lines:
        if line:
            cleaned_lines.append(line)
            previous_line_empty = False
        elif not previous_line_empty:
            cleaned_lines.append("")
            previous_line_empty = True

    return "\n".join(cleaned_lines)


## clean document ans replace with cleaned text

def clean_documents(documents):
    cleaned_documents = []

    for doc in documents:
        cleaned_content = clean_text(doc.page_content)

        # Skip empty documents
        if not cleaned_content:
            continue

        doc.page_content = cleaned_content
        cleaned_documents.append(doc)

    return cleaned_documents


# chunking documents 

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)

    return chunks

# filter chunks



def filter_chunks(chunks):
    filtered_chunks = []

    for chunk in chunks:
        text = chunk.page_content.strip()

        # Remove isolated page numbers and Roman numerals
        if re.fullmatch(r"\d+|[ivxlcdm]+", text, re.IGNORECASE):
            continue

        filtered_chunks.append(chunk)

    return filtered_chunks


# process pdf
def process_pdf(file_path: str):
    # 1. Load PDF
    documents = load_pdf(file_path)

    # 2. Clean documents
    cleaned_documents = clean_documents(documents)

    # 3. Split documents
    chunks = split_documents(cleaned_documents)

    # 4. Filter unwanted chunks
    filtered_chunks = filter_chunks(chunks)

    return filtered_chunks

# creating embdeddings

def create_embeddings():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings

# chroma db
def create_vector_store(chunks, embeddings):
    vector_store = Chroma(
        collection_name="it_support_handbook",
        embedding_function=embeddings,
        collection_metadata={"hnsw:space": "cosine"},
        host="localhost",
        port=8001
    )

    vector_store.add_documents(chunks)

    return vector_store