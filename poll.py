from pathlib import Path

file_path = Path("poll.txt")

while True:
    reason = input("Why do you like programming? (type 'quit' to stop): ")

    if reason.lower() == "quit":
        print("Thank you for participating in the poll!")
        break
    