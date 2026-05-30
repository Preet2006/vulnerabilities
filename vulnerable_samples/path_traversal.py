from pathlib import Path


def read_file(name):
    base = Path("./data")
    return (base / name).read_text()
