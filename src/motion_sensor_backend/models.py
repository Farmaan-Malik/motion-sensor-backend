from enum import Enum
from pydantic import BaseModel

class Activity(Enum):
    WALKING = "walking"
    RUNNING = "running"
    STATIONARY = "stationary"
    STAIRS_UP = "stairs_up"
    STAIRS_DOWN="stairs_down"

class AccelerationReading(BaseModel):
    x: float  
    y: float
    z: float
    timestamp: float


class MotionRecording(BaseModel):
    activity:Activity
    device:str
    sampling_frequency:float
    readings:list[AccelerationReading]
