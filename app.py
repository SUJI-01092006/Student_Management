# Student Management System (Full Version)

students = []

# Grade calculation
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "Fail"

# Add student
def add_student(name, mark):
    grade = calculate_grade(mark)
    students.append({
        "name": name,
        "mark": mark,
        "grade": grade
    })
    print(f"Student '{name}' added successfully!")

# View all students
def view_students():
    print("\n===== Student Records =====")
    if not students:
        print("No students available.")
    else:
        for s in students:
            print(f"Name: {s['name']}, Mark: {s['mark']}, Grade: {s['grade']}")

# Search student
def search_student(name):
    for s in students:
        if s["name"].lower() == name.lower():
            print(f"Found → Name: {s['name']}, Mark: {s['mark']}, Grade: {s['grade']}")
            return
    print("Student not found.")

# Delete student
def delete_student(name):
    global students
    for s in students:
        if s["name"].lower() == name.lower():
            students.remove(s)
            print(f"Student '{name}' deleted successfully!")
            return
    print("Student not found.")

# Update student marks
def update_student(name, new_mark):
    for s in students:
        if s["name"].lower() == name.lower():
            s["mark"] = new_mark
            s["grade"] = calculate_grade(new_mark)
            print(f"Student '{name}' updated successfully!")
            return
    print("Student not found.")

# Analysis (Topper & Average)
def analyze_students():
    if not students:
        print("No data to analyze.")
        return

    total = 0
    topper = students[0]

    for s in students:
        total += s["mark"]
        if s["mark"] > topper["mark"]:
            topper = s

    avg = total / len(students)

    print("\n===== Analysis =====")
    print(f"Topper: {topper['name']} ({topper['mark']})")
    print(f"Average Marks: {avg:.2f}")

# -----------------------------
# Demo execution (for CI pipeline)
# -----------------------------

print("===== Student Management System =====")

add_student("Suji", 87)
add_student("Ravi", 45)
add_student("Anu", 92)

view_students()

search_student("Suji")

update_student("Ravi", 60)

delete_student("Anu")

view_students()

analyze_students()

print("\nCI Pipeline Build Successful ✅")
