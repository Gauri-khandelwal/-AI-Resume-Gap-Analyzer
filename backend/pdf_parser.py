import pymupdf


def extract_text(pdf_path):

    doc = pymupdf.open(pdf_path)

    all_text = ""

    for page in doc:
        text = page.get_text()
        all_text = all_text + text

    return all_text.strip()