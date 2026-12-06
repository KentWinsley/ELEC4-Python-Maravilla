
# ELEC4-Python-Maravilla

**ELEC 4 - Python Activities**

- **Name:** Kent Winsley R. Maravilla
- **Section:** IV-BSIT-C
- **Course:** ELEC 4 - Python

## Set 1 - Python Activities

| Activity | Description | Folder | Run |
| -------- | ----------- | ------ | --- |
| P1 | Student Grade Calculator | [P1](set1/p1/) | `python set1/p1/p1_grade_calculator.py` |
| P2 | Custom Student Utilities Module | [P2](set1/p2/) | `python set1/p2/p2_main.py` |
| P3 | Student Record Manager | [P3](set1/p3/) | `python set1/p3/p3_record_manager.py` |
| P4 | Safe Menu / Exceptions | [P4](set1/p4/) | `python set1/p4/p4_exceptions.py` |

## Set 2 - Python Activities

| Activity | Description | Folder | Run |
| -------- | ----------- | ------ | --- |
| P5 | Student Information File System | [P5](set2/p5/) | `python set2/p5/p5_file_system.py` |
| P6 | Recursion Toolkit | [P6](set2/p6/) | `python set2/p6/p6_recursion.py` |
| P7 | Student Management System with Classes | [P7](set2/p7/) | `python set2/p7/p7_classes.py` |
| P8 | Inheritance and Polymorphism | [P8](set2/p8/) | `python set2/p8/p8_inheritance.py` |

## Requirements

- Python must be installed.
- Run commands from the repository root unless stated otherwise.
- P2 uses the custom `student_utils.py` module located in the same folder as `p2_main.py`.
- P5 uses `students.txt` to store student records in the same folder as `p5_file_system.py`.
- P5–P8 use Python's built-in features and do not require additional package installations.

## How to Run

### P1 - Student Grade Calculator

Run the program:

```bash
python set1/p1/p1_grade_calculator.py
```

Enter grades and view the grade report:

```text
1
85
90
75
done
2
```

Test entering another set of grades:

```text
1
60
70
65
done
2
```

Test invalid inputs and menu choices:

```text
1
abc
101
done
2
9
3
```

### P2 - Custom Student Utilities Module

Run the program:

```bash
python set1/p2/p2_main.py
```

Test passing grades:

```text
85
90
70
done
```

Test failing grades:

```text
70
75
65
done
```

Test invalid inputs:

```text
abc
150
done
```

### P3 - Student Record Manager

Run the program:

```bash
python set1/p3/p3_record_manager.py
```

Add a student:

```text
1
Kent Maravilla
```

Test duplicate prevention:

```text
1
kent maravilla
```

Search for a student:

```text
3
kent
```

Display all students:

```text
4
```

Remove a student:

```text
2
kent maravilla
```

Test invalid menu choice and exit:

```text
9
5
```

### P4 - Safe Menu Program

Run the program:

```bash
python set1/p4/p4_exceptions.py
```

Test successful division:

```text
1
10
2
```

Test invalid number handling:

```text
1
abc
5
```

Test division by zero:

```text
1
10
0
```

Test opening an existing file:

```text
2
README.md
```

Test missing file handling:

```text
2
nonexistent.txt
```

Test invalid menu choice and exit:

```text
9
3
```

### P5 - Student Information File System

Run the program:

```bash
python set2/p5/p5_file_system.py
```

Add a new student record:

```text
1
2026007
Kent Winsley Repollo
IV-BSIT-C
90
```

Display all student records:

```text
2
```

Search for a student using their ID:

```text
3
2026007
```

Update an existing student record:

```text
4
2026007
Kent Winsley Maravilla

95
```

Exit the program:

```text
5
```

The program saves student records in `students.txt`, allowing records to remain available when the program is opened again.

### P6 - Recursion Toolkit

Run the program:

```bash
python set2/p6/p6_recursion.py
```

Test factorial:

```text
1
5
```

Test Fibonacci:

```text
2
7
```

Test sum of numbers from 1 to n:

```text
3
5
```

Test recursive list searching:

```text
4
apple banana orange
banana
```

Exit the program:

```text
5
```

### P7 - Student Management System with Classes

Run the program:

```bash
python set2/p7/p7_classes.py
```

The program automatically creates a Subject, Student, and Section object.

It also demonstrates:

- Adding students to a section.
- Updating a student's name.
- Updating a student's grade.
- Validating grades from 0 to 100.
- Displaying all students in the section.

No manual input is required. The program displays the student records when executed.

### P8 - Inheritance and Polymorphism

Run the program:

```bash
python set2/p8/p8_inheritance.py
```

The program demonstrates:

- Creating a parent class named `Person`.
- Creating child classes named `Student` and `Teacher`.
- Using `super().__init__()` to inherit common attributes.
- Overriding the `introduce()` method.
- Using a list of different objects to demonstrate polymorphism.

No manual input is required. The program displays the introductions of the Student and Teacher objects when executed.

## Set 1 Screenshots

### P1 - Student Grade Calculator

![P1 Output](set1/p1/screenshots/p1_output.png)

### P2 - Custom Student Utilities Module

![P2 Output](set1/p2/screenshots/p2_output.png)

### P3 - Student Record Manager

![P3 Output 1](set1/p3/screenshots/p3_output_1.png)

![P3 Output 2](set1/p3/screenshots/p3_output_2.png)

### P4 - Safe Menu Program

![P4 Output](set1/p4/screenshots/p4_output.png)

## Set 2 Screenshots

### P5 - Student Information File System

![P5 output 1](set2/p5/screenshots/p5_output_1.png)
![P5 output 2](set2/p5/screenshots/p5_output_2.png)
![P5 output 3](set2/p5/screenshots/p5_output_3.png)

### P6 - Recursion Toolkit

![P6 output 1](set2/p6/screenshots/p6_output_1.png)
![P6 output 2](set2/p6/screenshots/p6_output_2.png)

### P7 - Student Management System with Classes

![P7 output 1](set2/p7/screenshots/p7_output_1.png)
![P7 output 2](set2/p7/screenshots/p7_output_2.png)

### P8 - Inheritance and Polymorphism

![P8 Screenshot](set2/p8/screenshots/p8_output.png)

---

ELEC 4 Python activities for Set 1 and Set 2.
