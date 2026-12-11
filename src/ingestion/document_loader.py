
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook
import csv


def load_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        text += f"\n--- Page {page_number} ---\n"
        text += page_text

    return text


def load_docx(file_path):
    document = Document(file_path)
    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    # Also extract text from tables
    for table in document.tables:
        for row in table.rows:
            text += " | ".join(
                cell.text for cell in row.cells
            ) + "\n"

    return text


def load_txt(file_path):
    return Path(file_path).read_text(encoding="utf-8")


def load_markdown(file_path):
    return Path(file_path).read_text(encoding="utf-8")


def load_csv(file_path):
    text = ""

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            text += " | ".join(row) + "\n"

    return text


def load_excel(file_path):
    workbook = load_workbook(file_path, data_only=True)
    text = ""

    for sheet in workbook.worksheets:
        text += f"\nSheet: {sheet.title}\n"

        for row in sheet.iter_rows(values_only=True):
            values = [
                str(value) if value is not None else ""
                for value in row
            ]
            text += " | ".join(values) + "\n"

    return text


def load_document(file_path):
    extension = Path(file_path).suffix.lower()

    loaders = {
        ".pdf": load_pdf,
        ".docx": load_docx,
        ".txt": load_txt,
        ".md": load_markdown,
        ".csv": load_csv,
        ".xlsx": load_excel
    }

    if extension not in loaders:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    text = loaders[extension](file_path)

    if not text.strip():
        raise ValueError(
            "No readable text found in the document."
        )

    return text
def load_pdf_with_metadata(file_path):

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        if not page_text.strip():
            continue

        document = {
            "content": page_text,
            "metadata": {
                "source": Path(file_path).name,
                "file_path": str(file_path),
                "page": page_number,
                "file_type": "pdf"
            }
        }

        documents.append(document)

    return documents
