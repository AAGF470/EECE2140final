from models import Course, Student

def register(student, course, catalog) -> tuple[bool, str]:   # (success, message)
    if course not in catalog:
        return (False, "Course doesn't exist")

    reasons = []

    if course.id in student.completed:
        reasons.append("Student has already completed this course")

    if course.id in student.registered:
        reasons.append("Student is already registered for this course")

    if course.enrolled >= course.capacity:
        reasons.append("Course is full")

    if not has_prereqs(student, course):
        reasons.append("Student is missing prerequisites")

    if student.credits + course.credits > 13:
        reasons.append("Student can't register for more than 13 credits per semester")

    for other in catalog:
        if other.id != course.id and other.id in student.registered:
            if schedule_conflict(course, other):
                reasons.append("Schedule conflict with " + other.id)

    if reasons:
        return (False, "; ".join(reasons))

    # All checks passed: update both records
    student.registered.append(course.id)
    student.credits = student.credits + course.credits
    course.enrolled = course.enrolled + 1

    return (True, "Student registered for " + course.id)
    

    
    
def drop(student, course) -> tuple[bool, str]:
    for stu_class in student.registered:
        if stu_class == course.id:
            course.enrolled -= 1
            student.credits -= course.credits
            student.registered.remove(stu_class)
            return (True, stu_class + " was dropped")
        
    return (False, "Student is not registered for " + course.id)


def has_prereqs(student, course) -> bool:
    required = course.prereqs
    done = student.completed
    
    for require in required:
        if require not in done:
            return False

    return True



def to_minute(time_str):
    hours, minutes = time_str.split(":")
    return int(hours) * 60 + int(minutes)


def schedule_conflict(course_a, course_b) -> bool:
    a_day = course_a.schedule["day"]
    a_start = to_minute(course_a.schedule["start"])
    a_end = to_minute(course_a.schedule["end"])

    b_day = course_b.schedule["day"]
    b_start = to_minute(course_b.schedule["start"])
    b_end = to_minute(course_b.schedule["end"])

    if a_day == b_day:
        if a_start < b_end and b_start < a_end:
            return True
        else:
            return False
    else:
        return False


