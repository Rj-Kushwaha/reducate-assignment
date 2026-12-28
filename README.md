# Reducate AI and Data Science Assignment

This project is an offline PDF question-answering assistant built for Assignment 1.

## Source limitation

The AICTE e-KUMBH UG PDF currently in `document.pdf` is 9 pages, not 40 pages.
It is a public source, but it is not a complete 40+ page AI/Data Science syllabus.
It is used only to exercise the app and create a test set; do not report this as a
full curriculum evaluation.

Source: https://ekumbh.aicte-india.org/assets/document/UG.pdf

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ollama serve
ollama pull qwen2.5:1.5b
streamlit run app.py
```

Open the URL printed by Streamlit.

## Evaluation

The 25 questions are in `questions.csv`. `evaluate.py` prints all model answers to
`evaluation_results.csv`. It does not mark answers automatically.

```bash
python evaluate.py
```

## Files

- `rag.py`: PDF extraction, chunking, and retrieval
- `app.py`: Streamlit interface
- `evaluate.py`: answer generation and timing
- `questions.csv`: 25 test questions
- `universities.csv`: private university scoring sheet
- `scoring-method.md`: weights and explanation
