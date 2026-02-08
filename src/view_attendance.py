import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATTENDANCE_FILE = os.path.join(BASE_DIR, "attendance.csv")

if not os.path.exists(ATTENDANCE_FILE):
    print("❌ No attendance file found.")
    exit()

df = pd.read_csv(ATTENDANCE_FILE)

print("\n📊 ATTENDANCE REPORT\n")
print(df)

print("\n📅 Available Dates:")
print(df["Date"].unique())

choice = input("\nDo you want to filter by date? (y/n): ").lower()

if choice == "y":
    date = input("Enter date (YYYY-MM-DD): ")
    filtered = df[df["Date"] == date]
    print("\n📌 Attendance on", date)
    print(filtered)
