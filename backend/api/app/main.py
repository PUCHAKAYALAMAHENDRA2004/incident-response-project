from fastapi import FastAPI
from .queue_service import send_to_queue


app = FastAPI()

@app.post("/send-incident")
async def send_incident(incident: dict):
    send_to_queue(incident)
    return {"status": "success", "message": "Incident sent to queue ✅"}
