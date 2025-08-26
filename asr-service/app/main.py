from fastapi import FastAPI, WebSocket
from faster_whisper import WhisperModel
import numpy as np
from .utils import pcm16_bytes_to_float32
from .normalizer import normalize_text
import json

app = FastAPI()

print("Loading model... this may take a while first time")
model = WhisperModel("tiny", device="cpu")  # smallest model for demo

@app.get("/")
async def root():
    return {"message": "ASR service is running"}

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    buffer = np.zeros(0, dtype=np.float32)

    try:
        while True:
            data = await ws.receive_bytes()
            audio = pcm16_bytes_to_float32(data)
            buffer = np.concatenate([buffer, audio])

            # run transcription every ~1s of audio
            if buffer.shape[0] > 16000:
                segments, _ = model.transcribe(buffer, language="en")
                text = " ".join([s.text for s in segments])
                norm = normalize_text(text)
                await ws.send_text(json.dumps({"transcript": norm}))
                buffer = np.zeros(0, dtype=np.float32)
    except Exception as e:
        await ws.close()
