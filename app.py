import time

import streamlit as st
import ollama

from rag import load_document

MODEL = "qwen2.5:1.5b"
PDF_PATH = "document.pdf"

st.set_page_config(page_title="Offline AI Assistant", layout="wide")
st.title("Offline Curriculum Question Assistant")

try:
    chunks = load_document(PDF_PATH)
except Exception as exc:
    st.error(f"Could not read document.pdf: {exc}")
    st.stop()

question = st.text_input("Ask a question")
if st.button("Ask") and question.strip():
    from rag import retrieve

    start = time.perf_counter()
    context_chunks = retrieve(chunks, question)
    context = "\n\n".join(
        f"[Page {item['page']}]\n{item['text']}" for item in context_chunks
    )
    prompt = (
        "Answer only from the supplied curriculum text. "
        "If it is not supported, say: 'Not found in document.'\n\n"
        f"Curriculum text:\n{context}\n\nQuestion: {question}"
    )
    try:
        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0},
        )
        answer = response["message"]["content"].strip()
    except Exception as exc:
        answer = f"Error: Ollama is unavailable. {exc}"

    elapsed = time.perf_counter() - start
    st.subheader("Answer")
    st.write(answer)
    st.caption(f"Response time: {elapsed:.2f} seconds")
    st.subheader("Used passages")
    for item in context_chunks:
        st.markdown(f"**Page {item['page']}**")
        st.write(item["text"])
