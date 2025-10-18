import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext
from datetime import datetime
import os

# مسیر مطلق فایل یادداشت
FILENAME = os.path.join(os.path.dirname(__file__), "diary.txt")
PASSWORD = "1234"  # پسورد ورود

# --- بررسی پسورد ---
def check_password():
    pwd = simpledialog.askstring("Password", "Enter password:", show="*")
    if pwd != PASSWORD:
        messagebox.showerror("Error", "Incorrect password!")
        root.destroy()
    else:
        messagebox.showinfo("Welcome", "Access granted!")

# --- ذخیره یادداشت ---
def save_entry():
    try:
        text = text_area.get("1.0", tk.END).strip()
        if text:
            date = datetime.now().strftime("%Y-%m-%d %H:%M")
            entry = f"\n---\nDate: {date}\n{text}\n"
            with open(FILENAME, "a", encoding="utf-8") as f:
                f.write(entry)
            messagebox.showinfo("Saved", "✅ Your diary entry has been saved.")
            text_area.delete("1.0", tk.END)
    except Exception as e:
        print("Error in save_entry:", e)

# --- جستجو در یادداشت‌ها ---
def search_entries():
    try:
        query = search_entry.get().strip().lower()
        if not query:
            return
        if not os.path.exists(FILENAME):
            messagebox.showinfo("Info", "No diary file found.")
            return
        with open(FILENAME, "r", encoding="utf-8") as f:
            content = f.read()
        results = [entry for entry in content.split('---') if query in entry.lower()]
        result_text.delete("1.0", tk.END)
        if results:
            result_text.insert(tk.END, "\n---\n".join(results))
        else:
            result_text.insert(tk.END, "No entries found.")
    except Exception as e:
        print("Error in search_entries:", e)

# --- ایجاد رابط کاربری ---
root = tk.Tk()
root.title("Personal Diary")
root.geometry("650x600")  # اندازه پنجره

# اجرای بررسی پسورد بعد از 100 میلی‌ثانیه
root.after(100, check_password)

# TextBox برای نوشتن یادداشت
text_area = scrolledtext.ScrolledText(root, width=70, height=10)
text_area.pack(pady=10)

save_btn = tk.Button(root, text="Save Entry", command=save_entry, width=20, bg="lightgreen")
save_btn.pack(pady=5)

# فریم جستجو
search_frame = tk.Frame(root)
search_frame.pack(pady=10)
search_entry = tk.Entry(search_frame, width=40)
search_entry.pack(side=tk.LEFT, padx=5)
search_btn = tk.Button(search_frame, text="Search", command=search_entries, width=15, bg="lightblue")
search_btn.pack(side=tk.LEFT)

# TextBox برای نمایش نتایج جستجو
result_text = scrolledtext.ScrolledText(root, width=70, height=15)
result_text.pack(pady=10)

root.mainloop()