from sample_data import load_courses, load_students

HEADER_FMT = "{:<8} {:<30} {:>4} {:>16} {:>5} {:>5} {:>6}  {:<16} {:<20}"
ROW_FMT = HEADER_FMT


def format_schedule(course):
    sched = course.schedule
    if not sched:
        return "TBA"
    return f"{sched['day']} {sched['start']}-{sched['end']}"


def format_prereqs(course):
    return ", ".join(course.prereqs) if course.prereqs else "None"


def remaining_seats(course):
    return course.capacity - course.enrolled


def is_full(course):
    return remaining_seats(course) <= 0


def print_course_table(courses):
    print(HEADER_FMT.format("ID", "Name", "Cr", "Instructor", "Cap", "Enr", "Open", "Schedule", "Prereqs"))
    print("-" * 115)
    for c in courses:
        tag = " [FULL]" if is_full(c) else ""
        print(ROW_FMT.format(c.id, c.name, c.credits, c.instructor,
                              c.capacity, c.enrolled, remaining_seats(c),
                              format_schedule(c), format_prereqs(c)) + tag)


def find_course(catalog, course_id):
    key = course_id.strip().upper()
    for c in catalog:
        if c.id.strip().upper() == key:
            return c
    return None


def search_courses(catalog, *, text=None, open_only=False, credits=None, day=None):
    results = catalog
    if text:
        needle = text.strip().lower()
        results = [c for c in results if needle in c.id.lower() or needle in c.name.lower()]
    if open_only:
        results = [c for c in results if not is_full(c)]
    if credits is not None:
        results = [c for c in results if c.credits == credits]
    if day:
        key = day.strip().lower()
        results = [c for c in results if c.schedule.get("day", "").lower() == key]
    return results


def find_student(students, student_id):
    key = student_id.strip().upper()
    for s in students:
        if s.id.strip().upper() == key:
            return s
    return None


def print_student_info(student):
    print(f"ID: {student.id}    Name: {student.name}    Year: {student.year}")
    print(f"Total registered credits: {student.credits}")
    print(f"Completed courses:  {', '.join(student.completed) if student.completed else '(none)'}")
    print(f"Registered courses: {', '.join(student.registered) if student.registered else '(none)'}")


if __name__ == "__main__":
    print_course_table(load_courses())
    print()

    students = load_students()
    for test_id in ["S001", " s002 ", "S999"]:
        student = find_student(students, test_id)
        print(f"\nLookup {test_id!r}:")
        if student is None:
            print("  No student found with that ID.")
        else:
            print_student_info(student)

    courses = load_courses()
    print("\nSearch 'data':")
    print_course_table(search_courses(courses, text="data"))

    print("\nOpen seats only:")
    print_course_table(search_courses(courses, open_only=True))

    print("\nCredits == 4:")
    print_course_table(search_courses(courses, credits=4))

    print("\nDay == Mon:")
    print_course_table(search_courses(courses, day="Mon"))
