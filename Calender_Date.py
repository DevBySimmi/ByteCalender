from tkinter import *
from tkinter import ttk
import calendar
from datetime import datetime

# Window
root = Tk()
root.title("HexaDate")
root.geometry("850x700")
root.config(bg="#0d1117")

# 🌍 Indian + World Festivals & Holidays
holidays = {

    # 🇮🇳 Indian Holidays
    "01 Jan": "🎉 New Year",
    "14 Jan": "🪁 Makar Sankranti",
    "26 Jan": "🇮🇳 Republic Day",
    "08 Mar": "🌸 Holi",
    "10 Apr": "🌙 Eid al-Fitr",
    "14 Apr": "📖 Ambedkar Jayanti",
    "21 Apr": "🕉 Ram Navami",
    "17 Jun": "🐐 Bakrid",
    "15 Aug": "🇮🇳 Independence Day",
    "26 Aug": "👑 Janmashtami",
    "07 Sep": "🐘 Ganesh Chaturthi",
    "02 Oct": "🕊 Gandhi Jayanti",
    "12 Oct": "🎆 Dussehra",
    "31 Oct": "🪔 Diwali",
    "15 Nov": "🌕 Guru Nanak Jayanti",
    "25 Dec": "🎄 Christmas",

    # 🌍 World Festivals
    "14 Feb": "💖 Valentine's Day",
    "08 Mar": "👩 Women's Day",
    "01 Apr": "😂 April Fools Day",
    "22 Apr": "🌎 Earth Day",
    "16 Jun": "👨 Father's Day",
    "21 Jun": "🧘 Yoga Day",
    "07 Jul": "🍫 World Chocolate Day",
    "30 Jul": "🤝 Friendship Day",
    "31 Oct": "🎃 Halloween",
    "27 Nov": "🦃 Thanksgiving",
    "31 Dec": "🎊 New Year's Eve"
}

# 📅 Show Calendar Function
def show_calendar():

    year = int(year_box.get())

    month = selected_month.current() + 1

    cal = calendar.month(year, month)

    output.delete(1.0, END)

    output.insert(END, "⚡ HEXADATE CALENDAR ⚡\n\n")

    output.insert(END, cal)

    output.insert(END, "\n🌍 Festivals & Holidays 🌍\n\n")

    for date, festival in holidays.items():
        output.insert(END, f"{date} {year} ➜ {festival}\n")

# ⏰ Live Time Function
def update_time():

    current = datetime.now().strftime("%d-%m-%Y  |  %I:%M:%S %p")

    time_label.config(text=current)

    root.after(1000, update_time)

# 🔥 Title
title = Label(
    root,
    text="⚡ HEXADATE ⚡",
    font=("Consolas", 28, "bold"),
    bg="#0d1117",
    fg="#00ff99"
)
title.pack(pady=15)

# ⏰ Time Label
time_label = Label(
    root,
    font=("Consolas", 14, "bold"),
    bg="#0d1117",
    fg="#58a6ff"
)
time_label.pack()

update_time()

# 📦 Input Frame
frame = Frame(root, bg="#0d1117")
frame.pack(pady=20)

# Year Label
year_label = Label(
    frame,
    text="Year:",
    font=("Consolas", 14, "bold"),
    bg="#0d1117",
    fg="white"
)
year_label.grid(row=0, column=0, padx=10)

# Year Entry
year_box = Entry(
    frame,
    font=("Consolas", 14),
    width=10,
    justify="center",
    bg="#161b22",
    fg="#00ff99",
    insertbackground="white"
)
year_box.grid(row=0, column=1, padx=10)

# Month Label
month_label = Label(
    frame,
    text="Month:",
    font=("Consolas", 14, "bold"),
    bg="#0d1117",
    fg="white"
)
month_label.grid(row=0, column=2, padx=10)

# Month Dropdown
months = list(calendar.month_name)[1:]

selected_month = ttk.Combobox(
    frame,
    values=months,
    font=("Consolas", 12),
    state="readonly",
    width=15
)
selected_month.grid(row=0, column=3, padx=10)

selected_month.current(0)

# 📅 Show Button
show_btn = Button(
    root,
    text="SHOW CALENDAR 📅",
    font=("Consolas", 13, "bold"),
    bg="#00ff99",
    fg="black",
    padx=15,
    pady=5,
    command=show_calendar
)
show_btn.pack(pady=10)

# 🖥 Output Box
output = Text(
    root,
    width=85,
    height=28,
    font=("Consolas", 10),
    bg="#161b22",
    fg="#c9d1d9",
    bd=0
)
output.pack(pady=15)

root.mainloop()