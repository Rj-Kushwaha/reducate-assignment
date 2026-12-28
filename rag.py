import re
from pathlib import Path

from pypdf import PdfReader

CHUNK_WORDS = 200


def extract_pages(pdf_path: str) -> list[dict]:
    pages = []
    reader = PdfReader(pdf_path)
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            pages.append({"page": number, "text": text})
    return pages


def chunk_pages(pages: list[dict], chunk_words: int = CHUNK_WORDS) -> list[dict]:
    chunks = []
    for page in pages:
        words = page["text"].split()
        for start in range(0, len(words), chunk_words):
            chunk = " ".join(words[start:start + chunk_words])
            chunks.append({"page": page["page"], "text": chunk})
    return chunks


def load_document(pdf_path: str) -> list[dict]:
    return chunk_pages(extract_pages(pdf_path))


def retrieve(chunks: list[dict], question: str, limit: int = 3) -> list[dict]:
    terms = set(re.findall(r"[a-z0-9]+", question.lower()))
    scored = []
    for chunk in chunks:
        words = set(re.findall(r"[a-z0-9]+", chunk["text"].lower()))
        score = len(terms & words)
        scored.append((score, chunk))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [chunk for score, chunk in scored[:limit] if score > 0]