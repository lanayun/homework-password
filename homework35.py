import tkinter as tk

def check_strength(event=None):
    password = entry.get()
    length = len(password)

    if length < 6:
        result.set("Weak password (too short).")
    elif 6 <= length < 10:
        result.set("Moderate password.")
    elif 10 <= length < 14:
        result.set("Strong password.")
    else:
        result.set("Very strong password!")


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("300x200")


entry = tk.Entry(root, show="*", width=25)
entry.pack(pady=10)


entry.bind("<Return>", check_strength)


btn = tk.Button(root, text="Check Strength", command=check_strength)
btn.pack(pady=5)


result = tk.StringVar()
result_label = tk.Label(root, textvariable=result, fg="blue")
result_label.pack(pady=5)



root.mainloop()