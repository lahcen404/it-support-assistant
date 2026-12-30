
from langchain_pymupdf4llm import PyMuPDF4LLMLoader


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