from pypdf import PdfReader
from pathlib import Path

def extract_text_from_pdf(path_or_bytes):
    """
    Accepts a pathlib.Path or bytes or str path. Returns extracted text.
    """
    if isinstance(path_or_bytes, (bytes, bytearray)):
        from io import BytesIO
        reader = PdfReader(BytesIO(path_or_bytes))
    else:
        reader = PdfReader(str(path_or_bytes))
    texts = []
    for page in reader.pages:
        try:
            texts.append(page.extract_text() or "")
        except Exception:
            texts.append("")
    return "\n".join(texts)
