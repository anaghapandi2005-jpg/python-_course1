from pathlib import Path
path=Path("missing.txt")
try:
    contents = path.read_text(encoding="utf-8")
    print(contents)
except Exception:
    print("file not found")


