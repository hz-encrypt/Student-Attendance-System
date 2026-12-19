from database import AttendanceDatabase
import csv
db = AttendanceDatabase()


def mark_attendance():
    students = db.load_students()
    print("\n---Mark attendance---")
    if not students:
        print("No students found.")
        return
    print(f"Loaded {len(students)} students")
    subject = input("Enter Subject > ")
    if not subject:
        print("Subject can't be empty!")
        return
    for student in students:
        print(f"Student : {student['name']} Roll Numeber : {student['id']}")
        
        option = input("Mark attendance (p/a) >  ").lower()

        if option == "p":
            status = "Present"
        else:
            status = "Absent"

        db.save_attendance(student['id'],subject,status)
        print(f"Marked as {status}\n")

    print("All attendance saved to Records folder ")

def view_attendance():
    students = db.load_students()
    print("\n---Student List---")
    
    if not students:
        print("No students found")

    for student in students:
        print(f"Roll Number {student['id']} | Student : {student['name']} ")

def view_all_attendance(): # view attendance from admin
    print("\n--- All Attendance Records ---")
    
    records = db.get_all_attendance()
    
    if not records:
        print("No attendance records found.")
        input("Press Enter to continue...")
        return
    
    student_records = {}
    for record in records:
        student_id = record['student_id']
        if student_id not in student_records:
            student_records[student_id] = {
                'present': 0,
                'total': 0,
                'subjects': set()
            }
        
        student_records[student_id]['total'] += 1
        if record['status'].lower() == 'present':
            student_records[student_id]['present'] += 1
        student_records[student_id]['subjects'].add(record.get('subject', 'General'))
    
    students = db.load_students()
    student_names = {s['id']: s['name'] for s in students}
    
    print(f"{'ID':<10} | {'Name':<25} | {'Present':<10} | {'Total':<10} | {'%':<10}")
    print("-" * 75)
    
    for student_id, data in student_records.items():
        name = student_names.get(student_id, "Unknown")
        percentage = round((data['present'] / data['total']) * 100, 2) if data['total'] > 0 else 0
        print(f"{student_id:<10} | {name:<25} | {data['present']:<10} | {data['total']:<10} | {percentage}%")
    
    print("-" * 75)
    print(f"Total Records: {len(records)}")
    input("\nPress Enter to continue...")

def admin(): # admin panel
    print("\n===Admin panel===")
    while True:
        print("1.Mark Attendance")
        print("2.View Students")
        print("3.View all Attendance")
        print("4.Back to menu")
        
        choice = input("Enter Choice > ")
        if choice == "1":
            mark_attendance()
        elif choice == "2":
            view_attendance()
        elif choice == "3":
            view_all_attendance()
        elif choice == "4":
            break
        else:
            print("Invalid Option")

def student(): # student panel
    print("\n===Student Portal===")
    id = input("Enter Student ID > ").strip()

    stats = db.student_stats(id)
    if not stats:
        print(f"No attendance for {id}.")
        input("Press Enter to go to main menu > ")
        return
    
    print(f"\n===Attendence Report for {id}===")
    print(f"overall : {stats['total_present']}/{stats['total_days']}")

    print("\n---Subject-wise display---")
    print(f"{'Subject':<15} | {'Present':<10} | {'Total':<10}")

    for subs,data in stats['subjects'].items():
        print(f"{subs:<15} | {data['present']:<10} | {data['total']:<10} ")

    print("-"*40)
    input("Press Enter to Continue > ")

def main():
    print("\n===Attendence System===")
    while True:
        print("1.Admin")
        print("2.Student")
        print("3.Exit")

        choice = input("Enter Choice > ")
        if choice == "1":
            admin()
        elif choice == "2":
            student()
        elif choice == "3":
            print("Good bye !")
            break
        else:
            print("Invalid input")
  
if __name__ == "__main__":
    main()
