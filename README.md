# Student Attendance System

A simple attendance app with a command-line version (`main.py`) and a Tkinter GUI (`attendance_gui_tkinter.py`). Attendance is saved as daily CSV files in a `records/` folder.

## Requirements

- Python 3.8 or newer
- tkinter (included with Python on Windows and macOS; on Linux install it with `sudo apt install python3-tk`)

No other packages are needed to run the app. See `requirements.txt`.

## Setup

1. Clone or download this project.
2. Create your student list. Copy the sample file and edit it:

   ```
   change name from students.sample.csv to students.csv and enter roll numbers in the 'id' column and names in the 'name' column
   ```

   `students.csv` must have this header, with one student per line:

   ```
   id,name
   201,Student One
   202,Student Two
   ```

   `students.csv` is in `.gitignore` so real student names are not pushed to GitHub.

## Run

```
python main.py                  # command-line version
python attendance_gui_tkinter.py   # GUI version
```

Run these from inside the project folder, or from anywhere. The app looks for `students.csv` and creates `records/` next to the program file.

## Build a Windows .exe (optional)

```
pip install -r requirements.txt
pyinstaller AttendanceSystem.spec
```

The executable is created in `dist/`. Copy `students.csv` next to `AttendanceSystem.exe`, because the file is read from outside the exe and is not bundled inside it.

## Troubleshooting

- **"students file not found"**: create `students.csv` as described in Setup, in the same folder as the program.
- **No students appear after editing in Excel**: save as "CSV UTF-8" or "CSV (Comma delimited)". The app handles the header correctly either way.
