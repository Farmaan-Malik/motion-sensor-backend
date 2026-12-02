import json
import pathlib
import uuid
from motion_sensor_backend.models import AccelerationReading, Activity, MotionRecording
from motion_sensor_backend.storage import retrieve_recording, store_recording
import pytest
from pydantic import ValidationError

def test_store_recording(tmp_path:pathlib.Path):
    test_recording_data = create_test_recording_data()
    recording_id = store_recording(test_recording_data,path=tmp_path)
    assert recording_id is not None
    assert isinstance(recording_id, uuid.UUID)
    assert tmp_path.joinpath(f"{recording_id}.json").exists()
    with open(tmp_path/f"{recording_id}.json","r") as f:
        saved_data = json.load(f)
        assert saved_data["activity"] == test_recording_data.activity.value
        assert saved_data["device"] == test_recording_data.device
        assert saved_data["sampling_frequency"] == test_recording_data.sampling_frequency
        assert len(saved_data["readings"]) == len(test_recording_data.readings)
        for i in range(len(saved_data["readings"])):
            assert saved_data["readings"][i]["x"] == test_recording_data.readings[i].x
            assert saved_data["readings"][i]["y"] == test_recording_data.readings[i].y
            assert saved_data["readings"][i]["z"] == test_recording_data.readings[i].z
            assert saved_data["readings"][i]["timestamp"] == test_recording_data.readings[i].timestamp

def test_exclusive_file_creation(tmp_path:pathlib.Path):
    test_recording_data = create_test_recording_data()
    recording_id = store_recording(test_recording_data,path=tmp_path)
    with pytest.raises(FileExistsError):
        with open(tmp_path/f"{recording_id}.json","x"):
            pass

def test_retrieve_recording(tmp_path:pathlib.Path):
    test_recording_data = create_test_recording_data()
    recording_id = store_recording(test_recording_data,path=tmp_path)
    retrieved_recording = retrieve_recording(recording_id,path=tmp_path)
    assert retrieved_recording is not None
    assert retrieved_recording == test_recording_data


def test_retrieve_nonexistent_recording(tmp_path:pathlib.Path):
    retrieved_recording = retrieve_recording(uuid.uuid4(),path=tmp_path)
    assert retrieved_recording is None


def test_nan_rejection():
    with pytest.raises(ValidationError):
        AccelerationReading(x=float("nan"), y=0, z=0, timestamp=0)

def test_sampling_frequency_rejection():
    with pytest.raises(ValidationError):
        MotionRecording(activity=Activity.WALKING, device="test_device", sampling_frequency=0, readings=[AccelerationReading(x=0, y=0, z=0, timestamp=0)])

def test_negative_sampling_frequency_rejection():
    with pytest.raises(ValidationError):
        MotionRecording(activity=Activity.WALKING, device="test_device", sampling_frequency=-10, readings=[AccelerationReading(x=0, y=0, z=0, timestamp=0)])

def create_test_recording_data()->MotionRecording:
    test_recording_data = MotionRecording(
        activity=Activity.WALKING, 
        device="test_device", 
        sampling_frequency=100.0, 
        readings=[AccelerationReading(x=0, y=0, z=0, timestamp=0)]
        )

    for i in range(4):
        test_recording_data.readings.append(AccelerationReading(x=i, y=i, z=i, timestamp=i*0.1))
    return test_recording_data


