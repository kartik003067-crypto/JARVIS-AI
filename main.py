import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).with_name(".env"))

app = FastAPI(title="JARVIS AI Backend", version="0.1.0")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "JARVIS AI"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model = os.getenv("OPENAI_MODEL", "").strip()

    # Free-first fallback: backend remains testable without an API key.
    if not api_key or not model:
        return ChatResponse(
            reply=(
                "JARVIS backend connected hai, lekin abhi cloud AI credentials configure nahi hain. "
                "Tumhara message mila: "
                f'"{request.message}". '
                "Backend ke .env file mein API key aur available model set karne par real AI responses enable honge."
            )
        )

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=model,
            instructions=(
                "You are JARVIS AI, a helpful personal assistant. "
                "Reply naturally in the language used by the user. "
                "If the user mixes Hindi and English, you may do the same. "
                "Be honest about limitations and never claim to have performed an action unless it was actually done."
            ),
            input=request.message,
        )
        return ChatResponse(reply=response.output_text or "I couldn't generate a response.")
    except Exception as exc:
        # Avoid returning credentials or internal stack traces to the mobile client.
        raise RuntimeError("AI provider request failed. Check backend logs and API configuration.") from exc
