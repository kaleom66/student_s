from datetime import datetime
from models import InvalidMarksError, RecordNotFoundError, DuplicateRecordError
from system_manager import AcademicSystem


def print_menu():
    print("\n--- STUDENT ACADEMIC MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student Record")
    print("4. Delete Student Record")
    print("5. Enter / Update Subject Marks")
    print("6. Record Daily Attendance")
    print("7. Display Student Academic Report")
    print("8. View All Students Summary")
    print("9. Exit")


def main():
    system = AcademicSystem()

    while True:
        print_menu()
        choice = input("Enter your choice (1-9): ").strip()

        try:
            if choice == "1":
                roll = input("Enter Roll Number: ")
                name = input("Enter Full Name: ")
                dept = input("Enter Department (e.g., AIML, CSE): ")
                system.add_student(roll, name, dept)
                print("✅ Student added successfully.")

            elif choice == "2":
                roll = input("Enter Roll Number to search: ")
                student = system.search_student(roll)
                print("🔎 Found:", student.get_details())

            elif choice == "3":
                roll = input("Enter Roll Number to update: ")
                name = input("Enter New Name (leave blank to keep current): ")
                dept = input("Enter New Department (leave blank to keep current): ")
                system.update_student(roll, name, dept)
                print("✅ Student record updated.")

            elif choice == "4":
                roll = input("Enter Roll Number to delete: ")
                system.delete_student(roll)
                print("🗑️ Student record deleted.")

            elif choice == "5":
                roll = input("Enter Roll Number: ")
                subject = input("Enter Subject Name: ")
                marks = float(input("Enter Marks (0-100): "))
                system.enter_marks(roll, subject, marks)
                print("✅ Marks recorded successfully.")

            elif choice == "6":
                roll = input("Enter Roll Number: ")
                default_date = datetime.now().strftime("%Y-%m-%d")
                date_str = input(f"Enter Date (YYYY-MM-DD) [Default: {default_date}]: ").strip()
                date_val = date_str if date_str else default_date
                status = input("Enter Status (P for Present / A for Absent): ")
                system.record_attendance(roll, date_val, status)
                print("✅ Attendance logged.")

            elif choice == "7":
                roll = input("Enter Roll Number: ")
                print("\n" + system.display_report(roll))

            elif choice == "8":
                if not system.students:
                    print("ℹ️ No student records available.")
                else:
                    print("\n--- ALL REGISTERED STUDENTS ---")
                    for s in system.students.values():
                        print("•", s.get_details())

            elif choice == "9":
                print("Exiting Student Academic Management System. Goodbye!")
                break

            else:
                print("⚠️ Invalid menu option. Please select a number between 1 and 9.")

        except (InvalidMarksError, RecordNotFoundError, DuplicateRecordError, ValueError) as e:
            print(f"❌ Validation/Record Error: {e}")
        except Exception as e:
            print(f"❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main()
