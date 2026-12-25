import tkinter as tk
from tkinter import messagebox


def submit_form():
    name = entry_name.get()
    dob = entry_dob.get()
    country = entry_country.get()

    if name == "" or dob == "" or country == "":
        messagebox.showwarning("Warning", "Kripya sabhi details bharein!")
    else:
        messagebox.showinfo("Success", f"Congratulations {name}! Form submit ho gaya hai.")
        root.destroy()  # Message ke baad window band ho jayegi

# Main window setup
root = tk.Tk()
root.title("User Form")
root.geometry("300x250")

# 1. Name Input
tk.Label(root, text="Name:").pack(pady=(10, 0))
entry_name = tk.Entry(root, width=30)
entry_name.pack(pady=5)

# 2. Date of Birth Input
tk.Label(root, text="Date of Birth (DD/MM/YYYY):").pack(pady=(5, 0))
entry_dob = tk.Entry(root, width=30)
entry_dob.pack(pady=5)

# 3. Country Input
tk.Label(root, text="Country:").pack(pady=(5, 0))
entry_country = tk.Entry(root, width=30)
entry_country.pack(pady=5)

# Submit Button
submit_btn = tk.Button(root, text="Submit", command=submit_form, bg="green", fg="white", width=15)
submit_btn.pack(pady=15)

# Run application
root.mainloop()
