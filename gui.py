
import tkinter as tk
from tkinter import messagebox
import json
from pathlib import Path

import sys

if getattr(sys, "frozen", False):
    file_name = Path(sys.executable).with_name("settings.json")
else:
    file_name = Path(__file__).with_name("settings.json")

# Default settings
settings = {
    "username": "Student",
    "theme": "light",
    "language": "English",
    "notifications": "on"
}

# Create application window
root = tk.Tk()
root.title("User Configuration Manager")
root.geometry("420x440")
root.resizable(False, False)

# Load saved settings
if file_name.exists():
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, dict):
                settings.update(data)
    except (OSError, ValueError):
        messagebox.showwarning(
            "Warning", "Could not load saved settings."
        )

# Variables
username = tk.StringVar(value=settings["username"])

theme = tk.StringVar(
    value=settings["theme"]
    if settings["theme"] in ("light", "dark")
    else "light"
)

language = tk.StringVar(value=settings["language"])

notifications = tk.BooleanVar(
    value=settings["notifications"] == "on"
)

# Save settings function
def save_settings():
    if not username.get().strip():
        messagebox.showerror(
            "Error", "Please enter a username."
        )
        return

    settings["username"] = username.get().strip()
    settings["theme"] = theme.get()
    settings["language"] = language.get()
    settings["notifications"] = (
        "on" if notifications.get() else "off"
    )

    try:
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(settings, file, indent=4)

        messagebox.showinfo(
            "Success", "Settings saved successfully!"
        )
    except OSError:
        messagebox.showerror(
            "Error", "Unable to save settings."
        )

# Change application theme
def apply_theme():
    if theme.get() == "dark":
        bg = "#222222"
        fg = "#ffffff"
    else:
        bg = "#f0f0f0"
        fg = "#222222"

    root.configure(bg=bg)
    frame.configure(bg=bg)

    for widget in frame.winfo_children():
        widget.configure(bg=bg, fg=fg)

        if isinstance(widget, tk.Entry):
            widget.configure(insertbackground=fg)

        if isinstance(widget, (tk.Radiobutton, tk.Checkbutton)):
            widget.configure(
                selectcolor=bg,
                activebackground=bg,
                activeforeground=fg
            )

    language_menu["menu"].configure(bg=bg, fg=fg)

    save_button.configure(
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white"
    )

# Main container
frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=25, pady=20)

# Application heading
tk.Label(
    frame,
    text="Personal Settings",
    font=("Arial", 20, "bold")
).pack(pady=(0, 15))

# Username
tk.Label(
    frame, text="Username", font=("Arial", 11)
).pack(anchor="w")

tk.Entry(
    frame,
    textvariable=username,
    font=("Arial", 12)
).pack(fill="x", pady=(5, 15), ipady=5)

# Theme selection
tk.Label(
    frame, text="Appearance", font=("Arial", 11)
).pack(anchor="w")

tk.Radiobutton(
    frame,
    text="Light Mode",
    variable=theme,
    value="light",
    command=apply_theme
).pack(anchor="w")

tk.Radiobutton(
    frame,
    text="Dark Mode",
    variable=theme,
    value="dark",
    command=apply_theme
).pack(anchor="w")

# Language selection
tk.Label(
    frame, text="Language", font=("Arial", 11)
).pack(anchor="w", pady=(10, 0))

language_menu = tk.OptionMenu(
    frame,
    language,
    "English",
    "Bahasa Melayu"
)
language_menu.pack(fill="x", pady=5)

# Notification preference
tk.Checkbutton(
    frame,
    text="Enable notifications",
    variable=notifications
).pack(anchor="w", pady=10)

# Save button
save_button = tk.Button(
    frame,
    text="Save Settings",
    font=("Arial", 12, "bold"),
    command=save_settings
)
save_button.pack(fill="x", ipady=5, pady=5)

# Footer
tk.Label(
    frame,
    text="User Configuration Manager | v1.0",
    font=("Arial", 9)
).pack(pady=10)

# Apply saved theme
apply_theme()

# Run application
root.mainloop()
