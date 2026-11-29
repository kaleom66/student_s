# 🎓 Student Academic Management System (OOP)

A modular, scalable, and maintainable **Student Academic Management System** built in Python using Object-Oriented Programming (OOP) principles. This project transitions a traditional procedural student management workflow into a robust software architecture featuring encapsulation, inheritance, polymorphism, abstraction, custom exception handling, and persistent CSV/Text file storage.

---

## 📌 1. Problem Analysis & Statement

Educational institutions require an accurate, automated system to manage student profiles, academic assessments, and daily attendance. Procedural scripts often suffer from tight coupling, data corruption, and poor scalability. 

**Objectives:**
* **Modularity & Reusability:** Separate entities (`Student`, `Subject`, `Attendance`, `Examination`) into independent classes.
* **Data Integrity:** Protect sensitive fields (like marks and roll numbers) via encapsulation and strict validation.
* **Persistence:** Store records reliably using structured `.csv` and `.txt` files.
* **Resilience:** Gracefully handle invalid inputs, missing records, and file I/O errors without crashing.

---

## 🏗️ 2. UML Class Diagram

```mermaid
classDiagram
    class Person {
        <<Abstract>>
        #_name: str
        #_roll_number: str
        +get_details()* str
    }

    class Student {
        -__department: str
        -__marks: dict~str, float~
        +roll_number: str
        +name: str
        +department: str
        +marks: dict
        +add_mark(subject: str, score: float)
        +calculate_average() float
        +calculate_grade() str
        +get_details() str
    }

    class Subject {
        +subject_code: str
        +subject_name: str
        +max_marks: float
    }

    class Attendance {
        +roll_number: str
        +date: str
        +status: str
        +format_record() str
    }

    class Examination {
        +exam_name: str
        +evaluate_grade(percentage: float)$ str
    }

    class AcademicSystem {
        -students: dict~str, Student~
        -attendance_logs: list~Attendance~
        +add_student(student: Student)
        +search_student(roll_no: str) Student
        +update_student(roll_no: str, name: str, dept: str)
        +delete_student(roll_no: str)
        +record_marks(roll_no: str, subject: str, marks: float)
        +record_attendance(roll_no: str, date: str, status: str)
        +display_report(roll_no: str)
        +save_to_files()
        +load_from_files()
    }

    Person <|-- Student : Inherits
    AcademicSystem "1" *-- "*" Student : Manages
    AcademicSystem "1" *-- "*" Attendance : Tracks
    Student "1" ..> "*" Subject : Evaluated In
    Student ..> Examination : Graded By
```

---

## 🔄 3. System Flowcharts

### A. Add Student & Search Student Flow
```mermaid
flowchart TD
    Start([Start]) --> Choice{Select Operation}
    Choice -->|Add Student| InputAdd[Input Roll No, Name, Dept]
    InputAdd --> CheckDup{Roll No Exists?}
    CheckDup -->|Yes| ErrDup[Raise DuplicateRecordError]
    CheckDup -->|No| CreateObj[Instantiate Student Object]
    CreateObj --> Save[Save to Dictionary & CSV]
    Save --> End([End])

    Choice -->|Search Student| InputSearch[Input Roll No]
    InputSearch --> CheckExist{Roll No Found?}
    CheckExist -->|No| ErrMiss[Raise RecordNotFoundError]
    CheckExist -->|Yes| ReturnObj[Display Student Details]
    ReturnObj --> End
```

### B. Grade Calculation & Attendance Tracking Flow
```mermaid
flowchart TD
    Start([Start]) --> Mode{Select Module}
    Mode -->|Calculate Grades| Fetch[Fetch Student Marks]
    Fetch --> ValidMarks{Marks Count > 0?}
    ValidMarks -->|No| ZeroAvg[Average = 0.0, Grade = N/A]
    ValidMarks -->|Yes| CalcAvg[Average = Sum / Total Subjects]
    CalcAvg --> GradeLogic{Evaluate Grade}
    GradeLogic -->|>= 90| APlus[Grade: A+]
    GradeLogic -->|>= 75| A[Grade: A]
    GradeLogic -->|>= 60| B[Grade: B]
    GradeLogic -->|>= 50| C[Grade: C]
    GradeLogic -->|< 50| F[Grade: F]

    Mode -->|Attendance Tracking| AttIn[Input Roll No, Date, Status P/A]
    AttIn --> VerifyStu{Student Exists?}
    VerifyStu -->|No| Err[Raise RecordNotFoundError]
    VerifyStu -->|Yes| AppendTxt[Append Log to attendance.txt]
```

---

## 📝 4. Pseudocode

### Module 1: Add & Search Student
```text
ALGORITHM AddStudent(roll_no, name, department)
BEGIN
    IF roll_no IS EMPTY OR name IS EMPTY THEN
        THROW ValueError("Fields cannot be empty")
    END IF
    IF roll_no EXISTS IN students_map THEN
        THROW DuplicateRecordError("Student already exists")
    END IF
    student_obj <- NEW Student(roll_no, name, department)
    students_map[roll_no] <- student_obj
    CALL SaveToCSV()
    PRINT "Student added successfully"
END

ALGORITHM SearchStudent(roll_no)
BEGIN
    IF roll_no NOT IN students_map THEN
        THROW RecordNotFoundError("Student record not found")
    END IF
    RETURN students_map[roll_no]
END
```

### Module 2: Calculate Grades & Attendance
```text
ALGORITHM CalculateGrade(student)
BEGIN
    marks_list <- student.GetMarks()
    IF LENGTH(marks_list) == 0 THEN
        RETURN "N/A"
    END IF
    avg <- SUM(marks_list) / LENGTH(marks_list)
    IF avg >= 90 THEN RETURN "A+"
    ELSE IF avg >= 75 THEN RETURN "A"
    ELSE IF avg >= 60 THEN RETURN "B"
    ELSE IF avg >= 50 THEN RETURN "C"
    ELSE RETURN "F"
    END IF
END

ALGORITHM RecordAttendance(roll_no, date, status)
BEGIN
    student <- CALL SearchStudent(roll_no)
    IF status NOT IN ["P", "A"] THEN
        THROW ValueError("Status must be P or A")
    END IF
    record <- NEW Attendance(roll_no, date, status)
    APPEND record TO attendance_logs
    WRITE record TO "data/attendance.txt"
END
```

---

## ⚙️ 5. How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/Student-Academic-Management-System.git
   cd Student-Academic-Management-System
   ```
2. Run the application (requires Python 3.8+):
   ```bash
   python main.py
   ```
