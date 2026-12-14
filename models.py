from dataclasses import dataclass, field

@dataclass
class Course:
    id: str                # e.g. "ECE101", stored/compared uppercase, stripped
    name: str
    credits: int
    instructor: str
    capacity: int
    enrolled: int = 0
    schedule: dict = field(default_factory=dict)   # {"day": "Mon", "start": "10:00", "end": "11:30"}
    prereqs: list = field(default_factory=list)     # list of course IDs

@dataclass
class Student:
    id: str
    name: str
    year: str               # Freshman/Sophomore/Junior/Senior
    completed: list = field(default_factory=list)   # course IDs
    registered: list = field(default_factory=list)  # course IDs
    credits: int = 0