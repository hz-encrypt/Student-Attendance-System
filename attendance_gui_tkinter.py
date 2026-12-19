import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import AttendanceDatabase
import csv
from datetime import datetime
import threading

class AttendanceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Attendance System")
        self.root.geometry("900x600")
        self.root.configure(bg='#f0f0f0')
        
        # Database connection
        self.db = AttendanceDatabase()
        
        # Create main menu
        self.show_main_menu()
    
    def clear_window(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_main_menu(self):
        """Display main menu"""
        self.clear_window()
        
        # Title
        title = tk.Label(self.root, text="ATTENDANCE SYSTEM", 
                        font=("Arial", 24, "bold"), bg='#f0f0f0', fg='#1a1a1a')
        title.pack(pady=30)
        
        subtitle = tk.Label(self.root, text="Welcome to the Attendance Management System",
                           font=("Arial", 12), bg='#f0f0f0', fg='#666')
        subtitle.pack(pady=10)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=40)
        
        # Admin button
        admin_btn = tk.Button(button_frame, text="👨‍💼 ADMIN PANEL", 
                             command=self.show_admin_menu,
                             width=20, height=3, font=("Arial", 12, "bold"),
                             bg='#2196F3', fg='white', cursor="hand2")
        admin_btn.grid(row=0, column=0, padx=20, pady=20)
        
        # Student button
        student_btn = tk.Button(button_frame, text="👨‍🎓 STUDENT PORTAL",
                               command=self.show_student_portal,
                               width=20, height=3, font=("Arial", 12, "bold"),
                               bg='#4CAF50', fg='white', cursor="hand2")
        student_btn.grid(row=0, column=1, padx=20, pady=20)
        
        # Exit button
        exit_btn = tk.Button(button_frame, text="❌ EXIT",
                            command=self.root.quit,
                            width=20, height=3, font=("Arial", 12, "bold"),
                            bg='#f44336', fg='white', cursor="hand2")
        exit_btn.grid(row=1, column=0, columnspan=2, padx=20, pady=20)
    
    def show_admin_menu(self):
        """Admin panel with options"""
        self.clear_window()
        
        # Header with back button
        header = tk.Frame(self.root, bg='#2196F3', height=60)
        header.pack(fill=tk.X)
        
        back_btn = tk.Button(header, text="← Back", command=self.show_main_menu,
                            bg='#1976D2', fg='white', font=("Arial", 10, "bold"))
        back_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        title = tk.Label(header, text="ADMIN PANEL", font=("Arial", 18, "bold"),
                        bg='#2196F3', fg='white')
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Main content
        content = tk.Frame(self.root, bg='#f0f0f0')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        button_frame = tk.Frame(content, bg='#f0f0f0')
        button_frame.pack(pady=40)
        
        # Mark Attendance button
        mark_btn = tk.Button(button_frame, text="📝 Mark Attendance",
                            command=self.show_mark_attendance,
                            width=25, height=2, font=("Arial", 11, "bold"),
                            bg='#FF9800', fg='white', cursor="hand2")
        mark_btn.pack(pady=10, fill=tk.X)
        
        # View Students button
        view_students_btn = tk.Button(button_frame, text="👥 View Students",
                                     command=self.show_student_list,
                                     width=25, height=2, font=("Arial", 11, "bold"),
                                     bg='#9C27B0', fg='white', cursor="hand2")
        view_students_btn.pack(pady=10, fill=tk.X)
        
        # View All Attendance button
        view_all_btn = tk.Button(button_frame, text="📊 View All Attendance Records",
                                command=self.show_all_attendance,
                                width=25, height=2, font=("Arial", 11, "bold"),
                                bg='#00BCD4', fg='white', cursor="hand2")
        view_all_btn.pack(pady=10, fill=tk.X)
        
        # Export Attendance button
        export_btn = tk.Button(button_frame, text="💾 Export to CSV",
                              command=self.export_attendance,
                              width=25, height=2, font=("Arial", 11, "bold"),
                              bg='#673AB7', fg='white', cursor="hand2")
        export_btn.pack(pady=10, fill=tk.X)
    
    def show_mark_attendance(self):
        """Mark attendance for students"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg='#FF9800', height=60)
        header.pack(fill=tk.X)
        
        back_btn = tk.Button(header, text="← Back", command=self.show_admin_menu,
                            bg='#F57C00', fg='white', font=("Arial", 10, "bold"))
        back_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        title = tk.Label(header, text="MARK ATTENDANCE", font=("Arial", 18, "bold"),
                        bg='#FF9800', fg='white')
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Content frame
        content = tk.Frame(self.root, bg='#f0f0f0')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Subject input
        tk.Label(content, text="Subject:", font=("Arial", 11, "bold"), bg='#f0f0f0').pack(anchor=tk.W)
        subject_entry = tk.Entry(content, font=("Arial", 10), width=40)
        subject_entry.pack(fill=tk.X, pady=(0, 20))
        
        # Load students
        try:
            students = self.db.load_students()
        except:
            messagebox.showerror("Error", "Could not load students from database")
            self.show_admin_menu()
            return
        
        if not students:
            messagebox.showwarning("No Students", "No students found in database")
            self.show_admin_menu()
            return
        
        # Student attendance table
        tk.Label(content, text=f"Students ({len(students)}):", font=("Arial", 11, "bold"), bg='#f0f0f0').pack(anchor=tk.W, pady=(0, 10))
        
        # Create frame for treeview
        tree_frame = tk.Frame(content)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview for students
        columns = ("ID", "Name", "Status")
        tree = ttk.Treeview(tree_frame, columns=columns, height=12, yscrollcommand=scrollbar.set)
        scrollbar.config(command=tree.yview)
        
        tree.column("#0", width=0, stretch=tk.NO)
        tree.column("ID", anchor=tk.W, width=60)
        tree.column("Name", anchor=tk.W, width=300)
        tree.column("Status", anchor=tk.CENTER, width=100)
        
        tree.heading("#0", text="")
        tree.heading("ID", text="Roll #")
        tree.heading("Name", text="Student Name")
        tree.heading("Status", text="Present/Absent")
        
        # Store student data
        self.attendance_data = {}
        for idx, student in enumerate(students):
            self.attendance_data[idx] = {"id": student['id'], "name": student['name'], "status": tk.StringVar(value="P")}
            status_var = self.attendance_data[idx]["status"]
            tree.insert(parent='', index='end', iid=idx, text='',
                       values=(student['id'], student['name'], ""))
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        # Mark attendance buttons (Present/Absent for selected)
        button_frame = tk.Frame(content, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=10)
        
        def mark_selected_present():
            selection = tree.selection()
            if not selection:
                messagebox.showwarning("No Selection", "Please select at least one student")
                return
            for item in selection:
                idx = int(item)
                self.attendance_data[idx]["status"].set("P")
                tree.item(item, values=(self.attendance_data[idx]["id"], 
                                       self.attendance_data[idx]["name"], "Present"))
        
        def mark_selected_absent():
            selection = tree.selection()
            if not selection:
                messagebox.showwarning("No Selection", "Please select at least one student")
                return
            for item in selection:
                idx = int(item)
                self.attendance_data[idx]["status"].set("A")
                tree.item(item, values=(self.attendance_data[idx]["id"], 
                                       self.attendance_data[idx]["name"], "Absent"))
        
        present_btn = tk.Button(button_frame, text="✓ Mark Present", command=mark_selected_present,
                               bg='#4CAF50', fg='white', font=("Arial", 10, "bold"), cursor="hand2")
        present_btn.pack(side=tk.LEFT, padx=5)
        
        absent_btn = tk.Button(button_frame, text="✗ Mark Absent", command=mark_selected_absent,
                              bg='#f44336', fg='white', font=("Arial", 10, "bold"), cursor="hand2")
        absent_btn.pack(side=tk.LEFT, padx=5)
        
        # Save button
        def save_attendance():
            subject = subject_entry.get().strip()
            if not subject:
                messagebox.showerror("Error", "Please enter subject name")
                return
            
            try:
                saved_count = 0
                for idx in self.attendance_data:
                    student_id = self.attendance_data[idx]["id"]
                    status = "Present" if self.attendance_data[idx]["status"].get() == "P" else "Absent"
                    self.db.save_attendance(student_id, subject, status)
                    saved_count += 1
                
                messagebox.showinfo("Success", f"Attendance saved for {saved_count} students!")
                self.show_admin_menu()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save attendance: {str(e)}")
        
        save_btn = tk.Button(content, text="💾 SAVE ATTENDANCE", command=save_attendance,
                            bg='#2196F3', fg='white', font=("Arial", 12, "bold"),
                            height=2, cursor="hand2")
        save_btn.pack(fill=tk.X, pady=10)
    
    def show_student_list(self):
        """Display list of all students"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg='#9C27B0', height=60)
        header.pack(fill=tk.X)
        
        back_btn = tk.Button(header, text="← Back", command=self.show_admin_menu,
                            bg='#7B1FA2', fg='white', font=("Arial", 10, "bold"))
        back_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        title = tk.Label(header, text="STUDENT LIST", font=("Arial", 18, "bold"),
                        bg='#9C27B0', fg='white')
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Content
        content = tk.Frame(self.root, bg='#f0f0f0')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        try:
            students = self.db.load_students()
        except:
            messagebox.showerror("Error", "Could not load students")
            self.show_admin_menu()
            return
        
        if not students:
            tk.Label(content, text="No students found", font=("Arial", 12), bg='#f0f0f0').pack(pady=20)
            return
        
        # Table
        columns = ("Roll#", "Name")
        tree_frame = tk.Frame(content)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=columns, height=20, yscrollcommand=scrollbar.set)
        scrollbar.config(command=tree.yview)
        
        tree.column("#0", width=0, stretch=tk.NO)
        tree.column("Roll#", anchor=tk.W, width=100)
        tree.column("Name", anchor=tk.W, width=400)
        
        tree.heading("#0", text="")
        tree.heading("Roll#", text="Roll Number")
        tree.heading("Name", text="Student Name")
        
        for idx, student in enumerate(students):
            tree.insert(parent='', index='end', iid=idx, text='',
                       values=(student['id'], student['name']))
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        # Info label
        info = tk.Label(content, text=f"Total Students: {len(students)}", 
                       font=("Arial", 10), bg='#f0f0f0', fg='#666')
        info.pack(pady=10)
    
    def show_all_attendance(self):
        """Show all attendance records with statistics"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg='#00BCD4', height=60)
        header.pack(fill=tk.X)
        
        back_btn = tk.Button(header, text="← Back", command=self.show_admin_menu,
                            bg='#0097A7', fg='white', font=("Arial", 10, "bold"))
        back_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        title = tk.Label(header, text="ATTENDANCE RECORDS", font=("Arial", 18, "bold"),
                        bg='#00BCD4', fg='white')
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Content
        content = tk.Frame(self.root, bg='#f0f0f0')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        try:
            records = self.db.get_all_attendance()
            students = self.db.load_students()
        except:
            messagebox.showerror("Error", "Could not load records")
            self.show_admin_menu()
            return
        
        if not records:
            tk.Label(content, text="No attendance records found", font=("Arial", 12), bg='#f0f0f0').pack(pady=20)
            return
        
        # Calculate statistics
        student_records = {}
        for record in records:
            student_id = record['student_id']
            if student_id not in student_records:
                student_records[student_id] = {'present': 0, 'total': 0, 'subjects': set()}
            
            student_records[student_id]['total'] += 1
            if record['status'].lower() == 'present':
                student_records[student_id]['present'] += 1
            student_records[student_id]['subjects'].add(record.get('subject', 'General'))
        
        student_names = {s['id']: s['name'] for s in students}
        
        # Table
        columns = ("Roll#", "Name", "Present", "Total", "Percentage")
        tree_frame = tk.Frame(content)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=columns, height=15, yscrollcommand=scrollbar.set)
        scrollbar.config(command=tree.yview)
        
        tree.column("#0", width=0, stretch=tk.NO)
        tree.column("Roll#", anchor=tk.W, width=80)
        tree.column("Name", anchor=tk.W, width=250)
        tree.column("Present", anchor=tk.CENTER, width=80)
        tree.column("Total", anchor=tk.CENTER, width=80)
        tree.column("Percentage", anchor=tk.CENTER, width=100)
        
        tree.heading("#0", text="")
        tree.heading("Roll#", text="Roll#")
        tree.heading("Name", text="Name")
        tree.heading("Present", text="Present")
        tree.heading("Total", text="Total")
        tree.heading("Percentage", text="Percentage")
        
        for idx, (student_id, data) in enumerate(student_records.items()):
            name = student_names.get(student_id, "Unknown")
            percentage = round((data['present'] / data['total']) * 100, 2) if data['total'] > 0 else 0
            tree.insert(parent='', index='end', iid=idx, text='',
                       values=(student_id, name, data['present'], data['total'], f"{percentage}%"))
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        # Summary
        summary_frame = tk.Frame(content, bg='#fff', relief=tk.SUNKEN, bd=1)
        summary_frame.pack(fill=tk.X, pady=10)
        
        summary_text = f"Total Records: {len(records)} | Total Students: {len(student_records)}"
        summary_label = tk.Label(summary_frame, text=summary_text, font=("Arial", 10),
                                bg='#fff', fg='#333', pady=5)
        summary_label.pack(anchor=tk.W, padx=10)
    
    def export_attendance(self):
        """Export attendance to CSV"""
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                 filetypes=[("CSV files", "*.csv")])
        if not file_path:
            return
        
        try:
            records = self.db.get_all_attendance()
            students = self.db.load_students()
            
            if not records:
                messagebox.showwarning("No Data", "No attendance records to export")
                return
            
            with open(file_path, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Roll#', 'Name', 'Subject', 'Status', 'Date'])
                
                for record in records:
                    student_name = next((s['name'] for s in students if s['id'] == record['student_id']), 'Unknown')
                    writer.writerow([
                        record['student_id'],
                        student_name,
                        record.get('subject', 'N/A'),
                        record['status'],
                        record.get('time', 'N/A')
                    ])
            
            messagebox.showinfo("Success", f"Attendance exported to {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")
    
    def show_student_portal(self):
        """Student portal to view their attendance"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg='#4CAF50', height=60)
        header.pack(fill=tk.X)
        
        back_btn = tk.Button(header, text="← Back", command=self.show_main_menu,
                            bg='#388E3C', fg='white', font=("Arial", 10, "bold"))
        back_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        title = tk.Label(header, text="STUDENT PORTAL", font=("Arial", 18, "bold"),
                        bg='#4CAF50', fg='white')
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Content
        content = tk.Frame(self.root, bg='#f0f0f0')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Input frame
        input_frame = tk.Frame(content, bg='#f0f0f0')
        input_frame.pack(fill=tk.X, pady=20)
        
        tk.Label(input_frame, text="Enter Your Roll Number:", 
                font=("Arial", 11, "bold"), bg='#f0f0f0').pack(anchor=tk.W)
        
        id_entry = tk.Entry(input_frame, font=("Arial", 12), width=20)
        id_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Results frame (hidden by default)
        results_frame = tk.Frame(content, bg='#f0f0f0')
        results_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        def view_stats():
            student_id = id_entry.get().strip()
            if not student_id:
                messagebox.showerror("Error", "Please enter your roll number")
                return
            
            try:
                stats = self.db.student_stats(student_id)
                
                if not stats:
                    messagebox.showinfo("No Data", f"No attendance records found for {student_id}")
                    return
                
                # Clear previous results
                for widget in results_frame.winfo_children():
                    widget.destroy()
                
                # Overall stats
                overall_frame = tk.Frame(results_frame, bg='#e3f2fd', relief=tk.SUNKEN, bd=1)
                overall_frame.pack(fill=tk.X, pady=10)
                
                overall_text = f"Overall Attendance: {stats['total_present']}/{stats['total_days']} days ({round((stats['total_present']/stats['total_days']*100), 2)}%)" if stats['total_days'] > 0 else "No attendance data"
                tk.Label(overall_frame, text=overall_text, font=("Arial", 12, "bold"),
                        bg='#e3f2fd', fg='#1565C0', pady=10).pack(anchor=tk.W, padx=10)
                
                # Subject-wise breakdown
                if stats['subjects']:
                    tk.Label(results_frame, text="Subject-wise Attendance:", 
                            font=("Arial", 11, "bold"), bg='#f0f0f0').pack(anchor=tk.W, pady=(20, 10))
                    
                    columns = ("Subject", "Present", "Total")
                    tree_frame = tk.Frame(results_frame)
                    tree_frame.pack(fill=tk.BOTH, expand=True)
                    
                    scrollbar = ttk.Scrollbar(tree_frame)
                    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                    
                    tree = ttk.Treeview(tree_frame, columns=columns, height=8, yscrollcommand=scrollbar.set)
                    scrollbar.config(command=tree.yview)
                    
                    tree.column("#0", width=0, stretch=tk.NO)
                    tree.column("Subject", anchor=tk.W, width=200)
                    tree.column("Present", anchor=tk.CENTER, width=80)
                    tree.column("Total", anchor=tk.CENTER, width=80)
                    
                    tree.heading("#0", text="")
                    tree.heading("Subject", text="Subject")
                    tree.heading("Present", text="Present")
                    tree.heading("Total", text="Total")
                    
                    for idx, (subject, data) in enumerate(stats['subjects'].items()):
                        tree.insert(parent='', index='end', iid=idx, text='',
                                   values=(subject, data['present'], data['total']))
                    
                    tree.pack(fill=tk.BOTH, expand=True)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load statistics: {str(e)}")
        
        btn_frame = tk.Frame(content, bg='#f0f0f0')
        btn_frame.pack(fill=tk.X, pady=10)
        
        view_btn = tk.Button(btn_frame, text="📊 View My Attendance",
                            command=view_stats, bg='#4CAF50', fg='white',
                            font=("Arial", 11, "bold"), cursor="hand2")
        view_btn.pack(side=tk.LEFT)


if __name__ == "__main__":
    root = tk.Tk()
    app = AttendanceGUI(root)
    root.mainloop()
