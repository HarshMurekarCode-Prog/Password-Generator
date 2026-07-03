import csv
import os
from datetime import datetime

HISTORY_FILE = "history.txt"


# -----------------------------
# Create history file if needed
# -----------------------------
def create_history_file():
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            file.write("Date & Time | Password\n")


# -----------------------------
# Save Password
# -----------------------------
def save_password(password):
    create_history_file()

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(f"{current_time} | {password}\n")


# -----------------------------
# Load History
# -----------------------------
def load_history():
    create_history_file()

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    return lines[1:]  # Skip heading


# -----------------------------
# Search Password
# -----------------------------
def search_password(keyword):
    history = load_history()

    result = []

    for line in history:
        if keyword.lower() in line.lower():
            result.append(line.strip())

    return result


# -----------------------------
# Delete History
# -----------------------------
def clear_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        file.write("Date & Time | Password\n")


# -----------------------------
# Export TXT
# -----------------------------
def export_txt(filename="Password_History.txt"):
    history = load_history()

    with open(filename, "w", encoding="utf-8") as file:
        file.write("Password History\n")
        file.write("=" * 50 + "\n\n")

        for line in history:
            file.write(line)


# -----------------------------
# Export CSV
# -----------------------------
def export_csv(filename="Password_History.csv"):
    history = load_history()

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Date", "Time", "Password"])

        for line in history:

            if "|" not in line:
                continue

            date_time, password = line.split("|")

            date_time = date_time.strip()
            password = password.strip()

            if " " in date_time:
                date, time = date_time.split(" ", 1)
            else:
                date = date_time
                time = ""

            writer.writerow([date, time, password])


# -----------------------------
# Total Saved Passwords
# -----------------------------
def total_passwords():
    return len(load_history())


# -----------------------------
# Latest Password
# -----------------------------
def latest_password():
    history = load_history()

    if len(history) == 0:
        return None

    return history[-1].strip()


# -----------------------------
# Delete Last Password
# -----------------------------
def delete_last_password():

    history = load_history()

    if len(history) == 0:
        return

    history.pop()

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        file.write("Date & Time | Password\n")

        for line in history:
            file.write(line)


# -----------------------------
# Get All Passwords
# -----------------------------
def get_all_passwords():
    return [line.strip() for line in load_history()]


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    save_password("Example@123")

    print("History:")
    print(load_history())

    print("\nSearch:")
    print(search_password("Example"))

    print("\nLatest:")
    print(latest_password())

    print("\nTotal:")
    print(total_passwords())

    export_txt()
    export_csv()