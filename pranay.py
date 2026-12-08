import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Function to save attendance
def save_attendance():
    name = entry_name.get()
    roll = entry_roll.get()
    student_class = entry_class.get()
    status = attendance_var.get()
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if name == "" or roll == "" or student_class == "":
        messagebox.showerror("Error", "All fields are required!")
    else:
        try:
            with open("attendance.txt", "a") as file:
                file.write(f"{date}, {name}, {roll}, {student_class}, {status}\n")
            messagebox.showinfo("Success", "Attendance Saved Successfully!")
            # Clear the entry fields
            entry_name.delete(0, tk.END)
            entry_roll.delete(0, tk.END)
            entry_class.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {e}")

# Main Window
root = tk.Tk()
root.title("GUI Attendance System")
root.geometry("400x350")

# Labels and Entry Fields
tk.Label(root, text="Student Name").pack(pady=5)
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Roll Number").pack(pady=5)
entry_roll = tk.Entry(root)
entry_roll.pack()

tk.Label(root, text="Class").pack(pady=5)
entry_class = tk.Entry(root)
entry_class.pack()

tk.Label(root, text="Attendance").pack(pady=5)
attendance_var = tk.StringVar(value="Present")

tk.Radiobutton(root, text="Present", variable=attendance_var, value="Present").pack()
tk.Radiobutton(root, text="Absent", variable=attendance_var, value="Absent").pack()

tk.Button(root, text="Save Attendance", command=save_attendance).pack(pady=10)

root.mainloop()