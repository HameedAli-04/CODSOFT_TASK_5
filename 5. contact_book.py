import tkinter as tk
from tkinter import messagebox

contacts = {}

def add_contact():
    name, phone = name_entry.get().strip(), phone_entry.get().strip()
    if not name or not phone:
        messagebox.showwarning("Input Error", "Name & Phone required!")
        return
    contacts[name] = phone
    update_list()
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    messagebox.showinfo("Success", f"Contact '{name}' added!")

def delete_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a contact to delete!")
        return
    name = contact_list.get(selected).split(" - ")[0]
    del contacts[name]
    update_list()
    messagebox.showinfo("Deleted", f"Contact '{name}' removed!")

def search_contact():
    query = search_entry.get().strip().lower()
    contact_list.delete(0, tk.END)
    for name, phone in contacts.items():
        if query in name.lower() or query in phone:
            contact_list.insert(tk.END, f"{name} - {phone}")

def update_list():
    contact_list.delete(0, tk.END)
    for name, phone in contacts.items():
        contact_list.insert(tk.END, f"{name} - {phone}")

# GUI
root = tk.Tk()
root.title("📘 Contact Book")
root.geometry("400x450")
root.config(bg="#1e1e2e")

tk.Label(root, text="📒 Contact Book", font=("Helvetica", 16, "bold"), fg="#feca57", bg="#1e1e2e").pack(pady=10)

tk.Label(root, text="Name:", fg="white", bg="#1e1e2e").pack()
name_entry = tk.Entry(root, width=35)
name_entry.pack(pady=3)

tk.Label(root, text="Phone:", fg="white", bg="#1e1e2e").pack()
phone_entry = tk.Entry(root, width=35)
phone_entry.pack(pady=3)

btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Add", bg="#1dd1a1", fg="white", command=add_contact, width=8).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Delete", bg="#ff6b6b", fg="white", command=delete_contact, width=8).grid(row=0, column=1, padx=5)

tk.Label(root, text="🔍 Search:", fg="white", bg="#1e1e2e").pack()
search_entry = tk.Entry(root, width=35)
search_entry.pack(pady=3)
tk.Button(root, text="Search", bg="#54a0ff", fg="white", command=search_contact, width=10).pack(pady=5)

tk.Label(root, text="Contacts:", fg="#8395a7", bg="#1e1e2e").pack()
contact_list = tk.Listbox(root, width=40, height=10, bg="#222f3e", fg="white", selectbackground="#54a0ff")
contact_list.pack(pady=10)

tk.Button(root, text="Show All", bg="#576574", fg="white", command=update_list, width=15).pack(pady=5)
tk.Label(root, text="Made with ❤️ in Python", fg="#8395a7", bg="#1e1e2e").pack(side="bottom", pady=8)

root.mainloop()