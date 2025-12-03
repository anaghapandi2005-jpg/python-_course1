from pathlib import Path
birthday = input("Enter birthday: ")

content= Path("pi.txt").read_text(encoding="utf-8")

if birthday in content:
    print("Happy Birthday!")
else:
    print("No birthday found.")

