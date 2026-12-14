from sample_data import load_courses, load_students
from catalog import find_student, find_course, print_course_table, print_student_info, search_courses
from registration import register, drop


def select_student(students):
    while True:
        student_id = input("Enter your student ID: ")
        student = find_student(students, student_id)
        if student is not None:
            return student
        print(f"No student found with ID {student_id!r}. Try again.\n")


def print_menu():
    print("\n1. View all courses")
    print("2. Search/filter courses")
    print("3. View my info")
    print("4. Register for a course")
    print("5. Drop a course")
    print("0. Exit")
    return input("Choose an option: ").strip()


def do_search(courses):
    text = input("Search text (ID or name, blank to skip): ").strip() or None
    open_only = input("Open seats only? (y/n): ").strip().lower() == "y"
    credits_raw = input("Credit hours (blank to skip): ").strip()
    credits = None
    if credits_raw:
        try:
            credits = int(credits_raw)
        except ValueError:
            print(f"{credits_raw!r} isn't a number, ignoring that filter.")
    day = input("Meeting day (e.g. Mon, blank to skip): ").strip() or None

    results = search_courses(courses, text=text, open_only=open_only, credits=credits, day=day)
    if results:
        print_course_table(results)
    else:
        print("No courses match.")


def do_register(student, courses):
    course_id = input("Course ID to register for: ").strip()
    course = find_course(courses, course_id)
    if course is None:
        print(f"No course found with ID {course_id!r}.")
        return
    _, message = register(student, course, courses)
    print(message)


def do_drop(student, courses):
    course_id = input("Course ID to drop: ").strip()
    course = find_course(courses, course_id)
    if course is None:
        print(f"No course found with ID {course_id!r}.")
        return
    _, message = drop(student, course)
    print(message)


def main():
    courses = load_courses()
    students = load_students()

    print("=== University Course Registration ===")
    student = select_student(students)
    print(f"\nWelcome, {student.name}!")

    actions = {
        "1": lambda: print_course_table(courses),
        "2": lambda: do_search(courses),
        "3": lambda: print_student_info(student),
        "4": lambda: do_register(student, courses),
        "5": lambda: do_drop(student, courses),
    }

    while True:
        choice = print_menu()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid option, try again.")
        else:
            action()


if __name__ == "__main__":
    main()
