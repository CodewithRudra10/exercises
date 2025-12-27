# student_record={
# "name":"rudra",
# "age":15,
# "courses":["maths","data science","python"],
# "grades":{"maths":90, "data science":85, "python":92}



# }
# # print(student_record["name"])
# # print(student_record.update({"python":99}))
# # print(student_record)

# # for courses in (student_record):
# #     print(courses)
# # student_record["courses"].append("english")
# # student_record["grades"]["english"]=88

# # print(student_record.de("data science"))
# del student_record["grades"]["data science"]
# student_record["courses"].remove("data science")
# print(student_record)



# Simple Phonebook


# phonebook={
# "rudra":"122-455-788",
# "mom":"356-4478-3647",
# "bob":"2747-3675-89",

# }
# phonebook["dad"]="1164-378"
# print(phonebook["rudra"])
# phonebook.update({"bob":"1298-5474-37"})
# del phonebook["mom"]
# print(phonebook)
# name=input("enter the name:").lower()
# if name in phonebook:
#     print(f"{name.capitalize()}'s number : {phonebook[name]} ")
# else:
#     print("Sorry! name not found")
# for name, numbers in phonebook.items():
#     print(f"Name: {name.capitalize()} Phone:{numbers}")








def add_grade(students, name, subject, grade):
    """
    Adds a grade for a student in a specific subject.
    Creates student or subject if they don't exist.
    """
    # If student doesn't exist, create an empty dict for them
    if name not in students:
        students[name] = {}
    
    # If subject doesn't exist for this student, create an empty list
    if subject not in students[name]:
        students[name][subject] = []
    
    # Append the new grade
    students[name][subject].append(grade)


def get_average(students, name):
    """
    Returns the overall average of all grades for a student.
    Returns None if student not found or has no grades.
    """
    if name not in students:
        return None
    
    all_grades = []
    # Collect all grades from all subjects
    for subject_grades in students[name].values():
        all_grades.extend(subject_grades)
    
    if not all_grades:  # No grades recorded yet
        return None
    
    return round(sum(all_grades) / len(all_grades), 2)


def top_student(students):
    """
    Returns the name of the student with the highest overall average.
    Returns None if no students exist.
    """
    if not students:  # Empty dictionary
        return None
    
    best_student = None
    highest_avg = -1  # Start with impossible low value
    
    for name in students:
        avg = get_average(students, name)
        if avg is not None and avg > highest_avg:
            highest_avg = avg
            best_student = name
    
    return best_student


# --------------------- Example Usage ---------------------
students = {}

add_grade(students, "Rudra", "Math", 95)
add_grade(students, "Rudra", "Math", 88)
add_grade(students, "Rudra", "Physics", 92)
add_grade(students, "Alice", "Math", 99)
add_grade(students, "Alice", "English", 95)
add_grade(students, "Bob", "Physics", 85)
add_grade(students, "Bob", "Physics", 90)

print("Rudra's average:", get_average(students, "Rudra"))      # → 91.67
print("Alice's average:", get_average(students, "Alice"))      # → 97.0
print("Bob's average:", get_average(students, "Bob"))          # → 87.5
print("Top student:", top_student(students))                   # → Alice

print("\nFull students dict:")
print(students)