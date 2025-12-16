from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
LAST_REPLY = None
HAS_GREETED = False

from logic import detect_tone, detect_intent, choose_response_type
from responses import pick

app = FastAPI(title="Mein AI v0.1")
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def root():
    return FileResponse("static/index.html")

class Message(BaseModel):
    text: str

@app.post("/talk")
def talk(msg: Message):
    global LAST_REPLY, HAS_GREETED

    tone = detect_tone(msg.text)
    intent = detect_intent(msg.text)
    response_type = choose_response_type(intent)

    reply = pick(response_type, tone)

    # First-contact warmth
    if intent == "GREETING" and not HAS_GREETED:
        reply = pick("GREETING_WARM", tone)
        HAS_GREETED = True

    # Anti-repetition guard
    if reply == LAST_REPLY:
        reply = pick(response_type, tone)

    LAST_REPLY = reply

    return {
        "reply": reply,
        "tone": tone,
        "intent": intent
    }
