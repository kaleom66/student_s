# 🧪 Testing & Exception Handling Report

## 1. Functional Testing Matrix

| Test ID | Module | Test Scenario | Input Data | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FT-01** | Student Mgmt | Add a valid new student | Roll: `AIML101`, Name: `Aarav Sharma`, Dept: `AIML` | Student object created and saved to `students.csv` | ✅ Pass |
| **FT-02** | Student Mgmt | Search existing student | Roll: `AIML101` | Returns formatted student summary | ✅ Pass |
| **FT-03** | Student Mgmt | Update student department | Roll: `AIML101`, Dept: `CSE` | Department updated in memory and `students.csv` | ✅ Pass |
| **FT-04** | Marks Mgmt | Enter marks & compute grade | Subject: `Python`, Marks: `92` | Average = `92.0%`, Grade = `A+`, saved to `marks.csv` | ✅ Pass |
| **FT-05** | Attendance | Log daily attendance | Roll: `AIML101`, Date: `2026-11-29`, Status: `P` | Appends `2026-11-29 \| AIML101 \| Present` to `attendance.txt` | ✅ Pass |
| **FT-06** | Reporting | Generate academic report | Roll: `AIML101` | Displays full breakdown of marks, grade, and attendance % | ✅ Pass |
| **FT-07** | Student Mgmt | Delete student record | Roll: `AIML101` | Removes student from memory and updates CSV files | ✅ Pass |

---

## 2. Exception & Edge-Case Testing Report

| Test ID | Exception Category | Trigger Condition | Handled Exception Class | System Response |
| :--- | :--- | :--- | :--- | :--- |
| **EX-01** | Invalid Marks | Entering marks `< 0` or `> 100` (e.g., `105`) | `InvalidMarksError` | Rejects entry and prompts user with valid range (`0-100`). |
| **EX-02** | Non-Numeric Input | Entering text for marks (e.g., `"ninety"`) | `ValueError` | Catches conversion failure without terminating CLI loop. |
| **EX-03** | Missing Record | Searching/updating non-existent Roll No | `RecordNotFoundError` | Displays clear message that Roll Number does not exist. |
| **EX-04** | Duplicate Record | Adding a Roll Number already in system | `DuplicateRecordError` | Prevents overwriting existing student data. |
| **EX-05** | Invalid Attendance | Entering status other than `P` or `A` | `ValueError` | Rejects invalid status code and preserves `attendance.txt`. |
| **EX-06** | File I/O Error | Missing `data/` folder or CSV files on startup | `OSError` / `IOError` | Automatically initializes directory and CSV headers cleanly. |
