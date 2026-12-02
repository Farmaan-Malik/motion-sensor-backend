import logging
import uuid
from fastapi import FastAPI, HTTPException
from motion_sensor_backend.models import MotionRecording
from motion_sensor_backend.storage import retrieve_recording, store_recording

app = FastAPI()

@app.post("/api/v1/motion")
async def post_readings(recording:MotionRecording):
    readings = recording.readings
    if not readings:
       raise HTTPException(400, "No readings provided")
    recording_id=store_recording(recording)
    return {"message": "Readings posted", "data": {"recording_id": recording_id}}

@app.get("/api/v1/motion/{recording_id}")
async def get_recording(recording_id:uuid.UUID):
   recording = retrieve_recording(recording_id)
   logging.info(f"Retrieving recording {recording}")
   if not recording:
      raise HTTPException(404, "Recording not found")
   return {"message": "Recording retrieved", "data": recording.model_dump(mode="json")}