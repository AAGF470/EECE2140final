from models import Course, Student


def load_courses():
    return [
        Course("ECE101", "Introduction to Programming", 4, "Dr. Smith", 2,
               enrolled=2, schedule={"day": "Mon", "start": "09:00", "end": "10:00"},
               prereqs=[]),
        Course("ECE201", "Data Structures", 4, "Dr. Lee", 3,
               enrolled=1, schedule={"day": "Mon", "start": "10:00", "end": "11:30"},
               prereqs=["ECE101"]),
        Course("ECE301", "Algorithms", 3, "Dr. Patel", 25,
               enrolled=10, schedule={"day": "Wed", "start": "13:00", "end": "14:30"},
               prereqs=["ECE201"]),
        Course("ECE350", "Artificial Intelligence", 3, "Dr. Nguyen", 30,
               enrolled=5, schedule={"day": "Tue", "start": "11:30", "end": "13:00"},
               prereqs=["ECE201"]),
        Course("ECE401", "Machine Learning", 4, "Dr. Garcia", 20,
               enrolled=0, schedule={"day": "Thu", "start": "09:00", "end": "10:30"},
               prereqs=["ECE301"]),
        Course("MATH210", "Calculus III", 4, "Dr. Kim", 40,
               enrolled=12, schedule={"day": "Mon", "start": "11:00", "end": "12:30"},
               prereqs=[]),
        Course("ENGW100", "Expository Writing", 4, "Dr. Ortiz", 20,
               enrolled=3, schedule={"day": "Mon", "start": "11:30", "end": "12:30"},
               prereqs=[]),
        Course("ECE450", "Robotics Systems", 4, "Dr. Alvarez", 15,
               enrolled=3, schedule={"day": "Fri", "start": "10:00", "end": "11:30"},
               prereqs=["ECE301", "ECE350"]),
    ]


def load_students():
    return [
        Student("S001", "Alice Chen", "Sophomore",
                completed=["ECE101"], registered=["ECE201"], credits=4),
        Student("S002", "Ben Carter", "Freshman",
                completed=[], registered=[], credits=0),
       Student("S003", "Alex Alvarado", "Junior",
                completed=[], registered=[], credits=80),
       Student("S004", "Angel Flores", "Senior",
                completed=[], registered=[], credits=130),
    ]
