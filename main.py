import json
from pathlib import Path
file_name = Path(__file__).with_name("settings.json")

settings = {
    "username": "Student",
    "theme": "light",
    "language": "English",
    "notifications": "on"
}

# Load previously saved settings
if file_name.exists():
    with open(file_name, "r") as file:
        settings.update(json.load(file))

# Save settings
def save_settings():
    with open(file_name, "w") as file:
        json.dump(settings, file, indent=4)

# Display settings
def view_settings():
    for key, value in settings.items():
        print(f"{key}: {value}")

# Update settings
def update_settings():
    view_settings()
    key = input("Enter setting to change: ").lower()

    if key in settings:
        value = input("Enter new value: ")
        settings[key] = value
        save_settings()
        print("Setting updated successfully!")
    else:
        print("Setting not found.")

# Main menu
while True:
    print("\nUSER SETTINGS SYSTEM")
    print("1. View settings")
    print("2. Update settings")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        view_settings()
    elif choice == "2":
        update_settings()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
