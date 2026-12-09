def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=== Student Grade Calculator ===")
    name = input("Enter student name: ").strip()

    try:
        subject_count = int(input("Enter number of subjects: "))
        if subject_count <= 0:
            raise ValueError("Number of subjects must be positive.")

        marks = []
        for i in range(subject_count):
            while True:
                try:
                    mark = float(input(f"Enter marks for subject {i + 1} (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    print("Please enter a mark between 0 and 100.")
                except ValueError:
                    print("Please enter a valid number.")

        total = sum(marks)
        percentage = total / subject_count
        grade = calculate_grade(percentage)
        result = "Pass" if all(mark >= 35 for mark in marks) else "Fail"

        print("\n--- Student Report ---")
        print(f"Name: {name or 'Not provided'}")
        print(f"Total marks: {total:.2f} / {subject_count * 100}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        print(f"Result: {result}")

    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
