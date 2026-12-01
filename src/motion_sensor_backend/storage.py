import json
import pathlib
import uuid

from motion_sensor_backend.models import MotionRecording


def store_recording(recording:MotionRecording)->uuid.UUID:
    path = pathlib.Path("data/raw")
    recording_id=uuid.uuid4()
    path.mkdir(parents=True,exist_ok=True)
    with open(path/f"{recording_id}.json","x") as f:
        json.dump(recording.model_dump(mode="json"),f)
    return recording_id