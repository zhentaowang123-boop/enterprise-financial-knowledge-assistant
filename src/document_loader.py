from pathlib import Path
import pandas as pd
from pypdf import PdfReader
from docx import Document


def chunk_text(text, max_words=180, overlap=35):
    words = text.split()
    chunks = []

    if not words:
        return chunks

    start = 0
    while start < len(words):
        end = start + max_words
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start = end - overlap

        if start >= len(words):
            break

    return chunks


def load_pdf(file_path):
    file_path = Path(file_path)
    reader = PdfReader(str(file_path))
    records = []

    for page_index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        chunks = chunk_text(text)

        for chunk_index, chunk in enumerate(chunks):
            records.append({
                "text": chunk,
                "metadata": {
                    "file_name": file_path.name,
                    "file_type": "pdf",
                    "section": f"page {page_index}",
                    "page_number": page_index,
                    "sheet_name": "",
                    "row_number": "",
                    "chunk_id": chunk_index
                }
            })

    return records


def load_docx(file_path):
    file_path = Path(file_path)
    doc = Document(str(file_path))
    full_text = []

    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text.strip())

    text = "\n".join(full_text)
    chunks = chunk_text(text)
    records = []

    for chunk_index, chunk in enumerate(chunks):
        records.append({
            "text": chunk,
            "metadata": {
                "file_name": file_path.name,
                "file_type": "docx",
                "section": f"paragraph chunk {chunk_index}",
                "page_number": "",
                "sheet_name": "",
                "row_number": "",
                "chunk_id": chunk_index
            }
        })

    return records


def load_csv(file_path):
    file_path = Path(file_path)
    df = pd.read_csv(file_path)
    records = []

    for row_index, row in df.iterrows():
        row_text = "; ".join([f"{col}: {row[col]}" for col in df.columns])

        records.append({
            "text": row_text,
            "metadata": {
                "file_name": file_path.name,
                "file_type": "csv",
                "section": f"row {row_index + 1}",
                "page_number": "",
                "sheet_name": "",
                "row_number": row_index + 1,
                "chunk_id": row_index
            }
        })

    return records


def load_excel(file_path):
    file_path = Path(file_path)
    excel_file = pd.ExcelFile(file_path)
    records = []

    for sheet_name in excel_file.sheet_names:
        df = pd.read_excel(file_path, sheet_name=sheet_name)

        for row_index, row in df.iterrows():
            row_text = "; ".join([f"{col}: {row[col]}" for col in df.columns])

            records.append({
                "text": row_text,
                "metadata": {
                    "file_name": file_path.name,
                    "file_type": "xlsx",
                    "section": f"sheet {sheet_name}, row {row_index + 1}",
                    "page_number": "",
                    "sheet_name": sheet_name,
                    "row_number": row_index + 1,
                    "chunk_id": row_index
                }
            })

    return records


def load_document(file_path):
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        return load_pdf(file_path)

    if suffix == ".docx":
        return load_docx(file_path)

    if suffix == ".csv":
        return load_csv(file_path)

    if suffix in [".xlsx", ".xls"]:
        return load_excel(file_path)

    raise ValueError(f"Unsupported file type: {suffix}")


def load_documents_from_folder(folder_path):
    folder_path = Path(folder_path)
    all_records = []

    supported_types = [".pdf", ".docx", ".csv", ".xlsx", ".xls"]

    for file_path in folder_path.iterdir():
        if file_path.suffix.lower() in supported_types:
            records = load_document(file_path)
            all_records.extend(records)

    return all_records