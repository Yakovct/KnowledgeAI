import fitz  # PyMuPDF
import os

def parse_pdf(file_path):
    doc = fitz.open(file_path)

    pages = []

    for page_num, page in enumerate(doc):
        text = page.get_text()

        pages.append({
            "content": text,
            "source": os.path.basename(file_path),
            "page": page_num + 1,
            "type": "pdf"
        })

    return pages


def parse_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return [{
        "content": text,
        "source": os.path.basename(file_path),
        "page": 1,
        "type": "text"
    }]


def parse_file(file_path):
    ext = file_path.split(".")[-1].lower()

    if ext == "pdf":
        return parse_pdf(file_path)

    elif ext in ["txt", "md", "py", "js", "ts"]:
        return parse_text(file_path)

    else:
        raise ValueError("Unsupported file type")