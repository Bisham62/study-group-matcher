from matcher import match_students
from student import Student

def get_students():
    students = []
    n = int(input("Enter number of students: "))

    for _ in range(n):
        name = input("Name: ")
        subject = input("Subject: ")
        level = input("Level (Beginner/Intermediate/Advanced): ")
        availability = input("Availability (Morning/Evening): ")

        students.append(Student(name, subject, level, availability))

    return students


def main():
    students = get_students()
    groups = match_students(students)

    print("\nStudy Groups Formed:\n")
    for i, group in enumerate(groups, 1):
        print(f"Group {i}:")
        for student in group:
            print(f"  - {student}")
        print()

if __name__ == "__main__":
    main()
