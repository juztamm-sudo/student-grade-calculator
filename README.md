# Student Grade Calculator

A simple command-line Python application that calculates a student's total marks, percentage, grade, and pass/fail result.

## Project Description

The Student Grade Calculator accepts a student's name, the number of subjects, and marks for each subject. It then generates a short academic report. The program validates inputs to prevent invalid marks and subject counts.

## Technologies Used

- Python 3
- Python built-in functions and conditional statements
- Command-line interface (CLI)

## Features

- Accepts marks for any positive number of subjects
- Validates marks so they stay between 0 and 100
- Calculates total marks and average percentage
- Assigns a grade based on the percentage
- Displays Pass if every subject has at least 35 marks; otherwise displays Fail
- Handles invalid numeric input

## Grade Scale

| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

## How to Run

1. Install Python 3 from https://www.python.org/downloads/.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python grade_calculator.py
```

On some systems, use `python3` instead of `python`.

## Example

```text
=== Student Grade Calculator ===
Enter student name: Alex
Enter number of subjects: 3
Enter marks for subject 1 (0-100): 85
Enter marks for subject 2 (0-100): 90
Enter marks for subject 3 (0-100): 80

--- Student Report ---
Name: Alex
Total marks: 255.00 / 300
Percentage: 85.00%
Grade: A
Result: Pass
```

## Author

Created as an academic programming project.
