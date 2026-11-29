import csv
import os
from typing import Dict, List
from models import (
    Student,
    Attendance,
    RecordNotFoundError,
    DuplicateRecordError,
)


class AcademicSystem:
    """Core controller managing student records, marks, attendance, and file persistence."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.students_file = os.path.join(data_dir, "students.csv")
        self.marks_file = os.path.join(data_dir, "marks.csv")
        self.attendance_file = os.path.join(data_dir, "attendance.txt")

        self.students: Dict[str, Student] = {}
        self.attendance_logs: List[Attendance] = []

        self._ensure_storage()
        self.load_from_files()

    def _ensure_storage(self):
        """Creates data directory and default files if they do not exist."""
        try:
            os.makedirs(self.data_dir, exist_ok=True)
            if not os.path.exists(self.students_file):
                with open(self.students_file, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["RollNumber", "Name", "Department"])

            if not os.path.exists(self.marks_file):
                with open(self.marks_file, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["RollNumber", "Subject", "Marks"])

            if not os.path.exists(self.attendance_file):
                with open(self.attendance_file, "w", encoding="utf-8") as f:
                    f.write("Date | RollNumber | Status\n")
        except OSError as e:
            print(f"[File System Error] Could not initialize storage: {e}")

    # ---------------- STUDENT MANAGEMENT ----------------
    def add_student(self, roll_no: str, name: str, department: str):
        roll_key = roll_no.strip().upper()
        if not roll_key or not name.strip() or not department.strip():
            raise ValueError("Roll Number, Name, and Department are required.")
        if roll_key in self.students:
            raise DuplicateRecordError(f"Student with Roll Number '{roll_key}' already exists.")

        self.students[roll_key] = Student(roll_key, name, department)
        self.save_to_files()

    def search_student(self, roll_no: str) -> Student:
        roll_key = roll_no.strip().upper()
        if roll_key not in self.students:
            raise RecordNotFoundError(f"No student found with Roll Number '{roll_key}'.")
        return self.students[roll_key]

    def update_student(self, roll_no: str, new_name: str = "", new_dept: str = ""):
        student = self.search_student(roll_no)
        if new_name.strip():
            student.name = new_name
        if new_dept.strip():
            student.department = new_dept
        self.save_to_files()

    def delete_student(self, roll_no: str):
        roll_key = roll_no.strip().upper()
        if roll_key not in self.students:
            raise RecordNotFoundError(f"Cannot delete: Roll Number '{roll_key}' not found.")
        del self.students[roll_key]
        self.save_to_files()

    # ---------------- MARKS MANAGEMENT ----------------
    def enter_marks(self, roll_no: str, subject: str, score: float):
        student = self.search_student(roll_no)
        if not subject.strip():
            raise ValueError("Subject name cannot be empty.")
        student.add_mark(subject, score)
        self.save_to_files()

    # ---------------- ATTENDANCE MANAGEMENT ----------------
    def record_attendance(self, roll_no: str, date: str, status: str):
        student = self.search_student(roll_no)
        record = Attendance(student.roll_number, date, status)
        self.attendance_logs.append(record)
        try:
            with open(self.attendance_file, "a", encoding="utf-8") as f:
                f.write(record.format_record() + "\n")
        except IOError as e:
            print(f"[File Error] Failed to write attendance log: {e}")

    def get_attendance_report(self, roll_no: str) -> List[str]:
        student = self.search_student(roll_no)
        return [
            log.format_record()
            for log in self.attendance_logs
            if log.roll_number == student.roll_number
        ]

    # ---------------- ACADEMIC REPORT ----------------
    def display_report(self, roll_no: str) -> str:
        student = self.search_student(roll_no)
        att_records = self.get_attendance_report(roll_no)
        total_days = len(att_records)
        present_days = sum(1 for r in att_records if r.endswith("Present"))
        att_pct = round((present_days / total_days) * 100, 2) if total_days > 0 else 0.0

        lines = [
            "=" * 55,
            f"ACADEMIC REPORT: {student.name} ({student.roll_number})",
            f"Department     : {student.department}",
            "-" * 55,
            "SUBJECT MARKS:",
        ]
        if student.marks:
            for subj, score in student.marks.items():
                lines.append(f"  • {subj:<25}: {score}/100")
        else:
            lines.append("  • No marks recorded yet.")

        lines.extend([
            "-" * 55,
            f"Average Score  : {student.calculate_average()}%",
            f"Final Grade    : {student.calculate_grade()}",
            f"Attendance     : {present_days}/{total_days} days ({att_pct}%)",
            "=" * 55,
        ])
        return "\n".join(lines)

    # ---------------- FILE PERSISTENCE ----------------
    def save_to_files(self):
        try:
            with open(self.students_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["RollNumber", "Name", "Department"])
                for s in self.students.values():
                    writer.writerow([s.roll_number, s.name, s.department])

            with open(self.marks_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["RollNumber", "Subject", "Marks"])
                for s in self.students.values():
                    for subj, score in s.marks.items():
                        writer.writerow([s.roll_number, subj, score])
        except IOError as e:
            print(f"[File Error] Failed to save records: {e}")

    def load_from_files(self):
        try:
            if os.path.exists(self.students_file):
                with open(self.students_file, "r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        if row.get("RollNumber"):
                            self.students[row["RollNumber"]] = Student(
                                row["RollNumber"], row["Name"], row["Department"]
                            )

            if os.path.exists(self.marks_file):
                with open(self.marks_file, "r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        roll = row.get("RollNumber")
                        if roll in self.students:
                            self.students[roll].add_mark(row["Subject"], float(row["Marks"]))

            if os.path.exists(self.attendance_file):
                with open(self.attendance_file, "r", encoding="utf-8") as f:
                    next(f, None)  # Skip header
                    for line in f:
                        parts = [p.strip() for p in line.strip().split("|")]
                        if len(parts) == 3:
                            status_code = "P" if parts[2] == "Present" else "A"
                            self.attendance_logs.append(
                                Attendance(parts[1], parts[0], status_code)
                            )
        except (IOError, ValueError) as e:
            print(f"[File Load Error] Corrupted or unreadable data file: {e}")
