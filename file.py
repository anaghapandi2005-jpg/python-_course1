from pathlib import Path
path=Path("name.txt")
contents=path.read_text(encoding="utf-8")
print(contents)
from pathlib import Path
path=Path(r"C:\Users\HP\OneDrive\Desktop\info.txt.txt")
contents=path.read_text(encoding="utf-8")
print(contents)
 
from pathlib import Path
path=Path("missing.txt")
lines=path.read_text(encoding="utf-8").splitlines()
for line in lines:
    print(line)


