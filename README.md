# Advanced University Course Registration System

EECE2140 final project. Group of 2.

## Stack

Plain Python 3, standard library only. No NumPy/PyTorch — nothing here is numeric/ML,
it's data structures and control flow, so they'd just be unused imports.

Use `dataclasses` for `Course` and `Student`. No notebook for the actual app: this is a
menu-driven CLI with blocking `input()` loops, and notebook cells don't deal well with
that kind of interactive, repeatedly-re-run state. A notebook is fine on the side for
scratch-testing individual functions, but `main.py` is a script you run with
`python main.py`, not a notebook.

## How the "tables" work

There's no table widget — it's a terminal app, so a "table" is just print statements
with fixed-width columns:

```python
HEADER_FMT = "{:<8} {:<30} {:>4} {:>16} {:>6} {:>6}  {}"
ROW_FMT    = "{:<8} {:<30} {:>4} {:>16} {:>6} {:>6}  {}"

print(HEADER_FMT.format("ID", "Name", "Cr", "Instructor", "Seats", "Open", "Schedule"))
print("-" * 90)
for c in courses:
    open_seats = c.capacity - c.enrolled
    tag = " [FULL]" if open_seats == 0 else ""
    print(ROW_FMT.format(c.id, c.name, c.credits, c.instructor,
                          c.capacity, open_seats, format_schedule(c)) + tag)
```

Column widths are just picked to fit the data (course IDs are short, names are long).
`format_schedule(course)` turns the schedule dict into something like `Mon 10:00-11:30`.
No external table library needed — don't reach for `tabulate`/`rich` unless you want to;
plain `str.format`/f-strings are enough and keep the stack dependency-free.

One display function (`print_course_table(courses)`) is the single place this logic
lives — both students call it, nobody re-implements table printing.

## File layout

```
main.py          # menu loop, ties everything together
models.py        # Course, Student dataclasses + shared constants
catalog.py       # Student A: storage, listing/table, search & filter
registration.py  # Student B: register, drop, prereqs, conflict check
sample_data.py   # seed courses/students used to populate the system at startup
```

## Shared contract (agree on this first, before splitting off)

`models.py`:

```python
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
```

Function signatures both sides code against:

```python
# catalog.py
def find_course(catalog, course_id) -> Course | None
def find_student(students, student_id) -> Student | None
def print_course_table(courses) -> None
def search_courses(catalog, *, text=None, open_only=False, credits=None, day=None) -> list[Course]

# registration.py
def register(student, course, catalog) -> tuple[bool, str]   # (success, message)
def drop(student, course) -> tuple[bool, str]
def has_prereqs(student, course) -> bool
def schedule_conflict(course_a, course_b) -> bool
```

IDs are normalized once, in one place (strip + upper), probably in `find_course`/`find_student`.

## Task split

**Student A — catalog.py (Tasks 1–3)**
- Course/student storage, `print_course_table` (with FULL markers)
- `find_student` with existence check before any registration op
- `search_courses`: by ID/name (case-insensitive, partial match), open-seats-only,
  by credit hours, by day

**Student B — registration.py (Tasks 4–7)**
- `register`: all 6 rules, specific rejection reasons, updates both student and course
  records on success
- `has_prereqs`: supports multiple required prereqs
- `schedule_conflict`: minutes-since-midnight comparison, `start_A < end_B and start_B < end_A`,
  same-day only, back-to-back is not a conflict
- `drop`: validates registration, frees the seat immediately, does NOT add to completed

**Whoever finishes first** builds `main.py` (the menu loop) — that's integration work,
not a third workload.

## Next steps

- [ ] Confirm the data model above (field names/types) — once locked, don't change it
      without telling the other person
- [ ] Agree on sample data (`sample_data.py`) covering: a full course, a course with
      prereqs, two courses with overlapping times, one back-to-back pair
- [ ] Decide how rejected registrations report multiple violated rules (stretch goal)
