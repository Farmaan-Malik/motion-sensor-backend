from fastapi import FastAPI, HTTPException
from motion_sensor_backend.models import MotionRecording
from motion_sensor_backend.storage import store_recording

app = FastAPI()

@app.post("/api/v1/motion")
async def post_readings(recording:MotionRecording):
    readings = recording.readings
    if not readings:
       raise HTTPException(400, "No readings provided")
    recording_id=store_recording(recording)
    return {"message": "Readings posted", "data": {"recording_id": recording_id}}