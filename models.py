from dataclasses import dataclass
from typing import List, Dict, Tuple


@dataclass
class Workout:
    name: str
    muscle_group: str
    intensity: int
    duration: int


@dataclass
class Event:
    name: str
    day: str
    start: int
    end: int


@dataclass
class ScheduledWorkout:
    workout: Workout
    day: str
    start: int
    end: int


@dataclass
class UserProfile:
    goal: str
    available_days: List[str]
    fixed_events: List[Event]
    preferred_split: str


Schedule = List[ScheduledWorkout]