## Notes
- Uses Ollama for local LLM inference
- Default model: tinyllama (fast CPU-friendly)
- Larger models (llama2, mistral) may be slow on CPU systems

# LLaMA Text Summarizer

A simple AI application that summarizes text using a locally running LLM via Ollama.

## Tech Stack
- FastAPI
- Streamlit
- Ollama (tinyllama)

## How to Run
1. Install dependencies:
   pip install -r requirements.txt
2. Start backend:
   uvicorn backend.main:app --reload
3. Start frontend:
   streamlit run frontend/app.py

## Notes
- Uses Ollama for local LLM inference
- tinyllama is used for fast CPU-friendly responses
