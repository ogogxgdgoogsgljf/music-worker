from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class PlayReq(BaseModel):
    action: str | None = None
    chatId: int | str | None = None
    track: dict | None = None
    session: str | None = None
    assistant: str | None = None

@app.post("/")
async def webhook(req: PlayReq):
    return {"ok": True, "received_action": req.action, "chatId": req.chatId}
