from pathlib import Path 


def create_chunk():
    chunks=[]
    for file in Path("docs").glob("*.md"):
        chunks += [p.strip() for p in file.read_text(encoding="utf-8").split("\n\n") if p.strip()]

