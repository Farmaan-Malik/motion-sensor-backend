from enum import Enum
from pydantic import BaseModel, Field

class Activity(Enum):
    WALKING = "walking"
    RUNNING = "running"
    STATIONARY = "stationary"
    STAIRS_UP = "stairs_up"
    STAIRS_DOWN="stairs_down"

class AccelerationReading(BaseModel):
    x: float = Field(allow_inf_nan=False)
    y: float = Field(allow_inf_nan=False)
    z: float = Field(allow_inf_nan=False)
    timestamp: float = Field(allow_inf_nan=False)

class MotionRecording(BaseModel):
    activity:Activity
    device:str
    sampling_frequency: float = Field(gt=0, allow_inf_nan=False)
    readings:list[AccelerationReading]
