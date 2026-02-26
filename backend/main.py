from fastapi import FastAPI
import requests

app = FastAPI()

# URL interna dins la xarxa Docker
OLLAMA_URL = "http://ollama:11434/api/embed"


@app.get("/")
def root():
    return {"status": "Semantic Agent Running 🚀"}


@app.get("/embed-test")
def embed_test():
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "nomic-embed-text",
                "input": "Això és una prova semàntica"
            },
            timeout=30
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}