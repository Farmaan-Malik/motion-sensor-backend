import json
import logging
import pathlib
import uuid

from motion_sensor_backend.models import MotionRecording


def store_recording(recording:MotionRecording,path:pathlib.Path = pathlib.Path("data/raw"))->uuid.UUID:
    recording_id=uuid.uuid4()
    path.mkdir(parents=True,exist_ok=True)
    with open(path/f"{recording_id}.json","x") as f:
        json.dump(recording.model_dump(mode="json"),f,indent=4)
    return recording_id

def retrieve_recording(recording_id:uuid.UUID,path:pathlib.Path = pathlib.Path("data/raw"))->MotionRecording | None:
    file_path = path/f"{recording_id}.json"
    if not path.exists() or not file_path.exists():
        return None
    with open(file_path,"r") as f:
        logging.info(f"Retrieving recording {path}")
        return MotionRecording.model_validate(json.load(f))