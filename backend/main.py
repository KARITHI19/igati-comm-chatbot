from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

# FastAPI app
app = FastAPI()

# Load API Key (set in Render/Railway env vars)
MISTRAL_API_KEY = os.getenv("PadjBUFSHCla64s4Y1dgwQMtMpc8Losx")

# Base URL for Mistral API (direct endpoint)
MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"

# Input schema
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    """
    Handle chat requests from the frontend and forward to Mistral API.
    """
    if not MISTRAL_API_KEY:
        return {"reply": "⚠️ Backend misconfigured. Missing MISTRAL_API_KEY."}

    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-medium",  # change to desired model
        "messages": [
            {"role": "system", "content": "You are Igati Community Bot. Answer clearly and simply."},
            {"role": "user", "content": req.message}
        ]
    }

    try:
        response = requests.post(MISTRAL_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        # Extract bot reply
        reply = data["choices"][0]["message"]["content"]
        return {"reply": reply}

    except Exception as e:
        return {"reply": f"⚠️ Error contacting Mistral API: {str(e)}"}

@app.get("/")
def root():
    return {"status": "Igati backend running 🚀"}
