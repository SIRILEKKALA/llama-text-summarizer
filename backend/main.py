from fastapi import FastAPI, Form
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.post("/summarize/")
def summarize(text: str = Form(...)):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "tinyllama",
                "prompt": f"Summarize this in 3–4 sentences:\n\n{text}",
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "num_predict": 150
                }
            },
            timeout=300
        )

        data = response.json()
        return {"summary": data.get("response", "No response")}

    except Exception as e:
        return {"summary": "❌ Backend error", "error": str(e)}
