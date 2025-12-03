from pathlib import Path
path=Path("name.txt")
lines=path.read_text(encoding="utf-8").splitlines()
for line in lines:
        print(len(line))
        print(line.upper())
