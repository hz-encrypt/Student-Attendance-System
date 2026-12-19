import os
import sys
import csv
from datetime import datetime


def get_base_dir():
    """Folder the app lives in: next to database.py, or next to the .exe when packaged."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


BASE_DIR = get_base_dir()


class AttendanceDatabase:

    def __init__(self, folder_name=None):
        # Absolute path, so "records" is created next to the program
        # no matter which folder the app was started from.
        self.folder_name = folder_name or os.path.join(BASE_DIR, "records")
        os.makedirs(self.folder_name, exist_ok=True)

    # load students
    def load_students(self, filename=None):
        filename = filename or os.path.join(BASE_DIR, "students.csv")
        students = []

        if not os.path.isfile(filename):
            print(f"students file not found: {filename}")
            print("Copy students.sample.csv to students.csv and add your students.")
            return students

        # utf-8-sig also handles files saved from Excel, which add a hidden BOM
        with open(filename, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # strip spaces from headers and values, skip blank rows
                row = {k.strip(): (v or "").strip() for k, v in row.items() if k}
                if row.get("id"):
                    students.append(row)

        return students

    # save attendance
    def save_attendance(self, stdnt_id, subject, status):
        time = datetime.now()
        file_time = time.strftime("%Y-%m-%d")
        read_time = time.strftime("%d-%m-%Y,%H:%M %p")

        filename = os.path.join(self.folder_name, f"attendance_{file_time}.csv")
        file_exist = os.path.isfile(filename)

        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            header_name = ["time", "student_id", "subject", "status"]
            writer = csv.DictWriter(file, fieldnames=header_name)

            if not file_exist:
                writer.writeheader()

            writer.writerow({
                "time": read_time,
                "student_id": stdnt_id,
                "subject": subject,
                "status": status
            })

    def _attendance_files(self):
        if not os.path.exists(self.folder_name):
            return []
        return [
            os.path.join(self.folder_name, f)
            for f in os.listdir(self.folder_name)
            if f.startswith("attendance_") and f.endswith(".csv")
        ]

    def student_stats(self, student_id):
        total_days = 0
        total_present = 0
        subjects = {}

        for filepath in self._attendance_files():
            with open(filepath, mode="r", newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    if row["student_id"] == student_id:
                        total_days += 1

                        subject = row.get("subject", "General")
                        if subject not in subjects:
                            subjects[subject] = {"present": 0, "total": 0}

                        subjects[subject]["total"] += 1

                        if row["status"].lower() == "present":
                            total_present += 1
                            subjects[subject]["present"] += 1

        if total_days == 0:
            return None

        return {
            "student_id": student_id,
            "total_days": total_days,
            "total_present": total_present,
            "subjects": subjects
        }

    def get_all_attendance(self):
        all_records = []

        for filepath in self._attendance_files():
            with open(filepath, mode="r", newline="", encoding="utf-8") as file:
                all_records.extend(csv.DictReader(file))

        return all_records
