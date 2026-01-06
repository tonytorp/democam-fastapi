from pathlib import Path
from typing import Set

from fastapi import FastAPI, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DIR = BASE_DIR / "public"
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI()

clients: Set[WebSocket] = set()

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        clients.remove(ws)

@app.post("/upload")
async def upload(slot: str = "1", photo: UploadFile = File(...)):
    filename = f"{slot}.png"
    path = UPLOAD_DIR / filename
    path.write_bytes(await photo.read())

    message = {"slot": slot, "imageUrl": f"/uploads/{filename}"}

    for ws in list(clients):
        try:
            await ws.send_json(message)
        except Exception:
            clients.remove(ws)

    return message

app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")
app.mount("/", StaticFiles(directory=str(PUBLIC_DIR), html=True), name="public")
