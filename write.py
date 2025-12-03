from pathlib import Path
name = input("Enter your name: ")
file_path = Path("guest.txt")
file_path.write_text(name)

