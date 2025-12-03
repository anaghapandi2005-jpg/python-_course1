"""from pathlib import Path
file_path=Path("notes.txt")
content="hai"
file_path.write_text(content)"""

from pathlib import Path
try:
    num=int(input("Enter the number:"))
    div=10/num
    print(div)
except ZeroDivisionError:
    print("division by zero is not possible")
except ValueError:
    print("division by string is not possible")
    




