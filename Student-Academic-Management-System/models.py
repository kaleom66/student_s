from abc import ABC, abstractmethod
from typing import Dict


class InvalidMarksError(Exception):
    """Raised when entered marks are outside the valid range (0-100)."""
    pass


class RecordNotFoundError(Exception):
    """Raised when a requested student record does not exist."""
    pass


class DuplicateRecordError(Exception):
    """Raised when attempting to add a duplicate student roll number."""
    pass


class Person(ABC):
    """Abstract Base Class representing a person in the academic institution."""

    def __init__(self, roll_number: str, name: str):
        self._roll_number = roll_number.strip().upper()
        self._name = name.strip().title()

    @property
    def roll_number(self) -> str:
        return self._roll_number

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip().title()

    @abstractmethod
    def get_details(self) -> str:
        """Polymorphic method to return formatted details of the person."""
        pass


class Subject:
    """Represents an academic subject."""

    def __init__(self, subject_code: str, subject_name: str, max_marks: float = 100.0):
        self.subject_code = subject_code.strip().upper()
        self.subject_name = subject_name.strip().title()
        self.max_marks = max_marks


class Examination:
    """Utility class responsible for academic grading standards."""

    @staticmethod
    def evaluate_grade(average: float) -> str:
        if average >= 90:
            return "A+"
        elif average >= 75:
            return "A"
        elif average >= 60:
            return "B"
        elif average >= 50:
            return "C"
        return "F"


class Attendance:
    """Represents a single daily attendance entry for a student."""

    def __init__(self, roll_number: str, date: str, status: str):
        status_clean = status.strip().upper()
        if status_clean not in ("P", "A"):
            raise ValueError("Attendance status must be 'P' (Present) or 'A' (Absent).")
        self.roll_number = roll_number.strip().upper()
        self.date = date.strip()
        self.status = status_clean

    def format_record(self) -> str:
        status_label = "Present" if self.status == "P" else "Absent"
        return f"{self.date} | {self.roll_number} | {status_label}"


class Student(Person):
    """Concrete class representing a Student, inheriting from Person."""

    def __init__(self, roll_number: str, name: str, department: str):
        super().__init__(roll_number, name)
        self.__department = department.strip().upper()
        self.__marks: Dict[str, float] = {}

    @property
    def department(self) -> str:
        return self.__department

    @department.setter
    def department(self, value: str):
        if not value or not value.strip():
            raise ValueError("Department cannot be empty.")
        self.__department = value.strip().upper()

    @property
    def marks(self) -> Dict[str, float]:
        return dict(self.__marks)

    def add_mark(self, subject: str, score: float):
        if not (0.0 <= score <= 100.0):
            raise InvalidMarksError(f"Invalid score {score}. Marks must be between 0 and 100.")
        self.__marks[subject.strip().title()] = round(float(score), 2)

    def calculate_average(self) -> float:
        if not self.__marks:
            return 0.0
        return round(sum(self.__marks.values()) / len(self.__marks), 2)

    def calculate_grade(self) -> str:
        if not self.__marks:
            return "N/A"
        return Examination.evaluate_grade(self.calculate_average())

    def get_details(self) -> str:
        """Polymorphic implementation of Person.get_details()."""
        avg = self.calculate_average()
        grade = self.calculate_grade()
        return (
            f"Roll No: {self.roll_number} | Name: {self.name} | "
            f"Dept: {self.department} | Avg: {avg}% | Grade: {grade}"
        )
