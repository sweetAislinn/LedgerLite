'''
data.py

Gather date from local files
'''

from pathlib import Path
from monthly_record import MonthRecord

'''
p = Path("data/example.txt")

p.name       # "example.txt"
p.stem       # "example"
p.suffix     # ".txt"
p.parent     # "data"
p.parents    # sequence of parent directories
p.exists()   # True or False
p.is_file()  # True if it is a file
p.is_dir()   # True if it is a directory
'''

def gather_files(folder: str, file_type: list[str], flg_recursive=True) -> list[Path]:
    """
    Collect files matching the given extensions.

    Args:
        folder: Root directory to search.
        file_type: List of extensions, e.g. [".txt", ".csv"].
                   Extensions without a leading dot are normalized.
        flg_recursive: Whether to search subdirectories recursively.

    Returns:
        List of matching file paths.
    """
    root = Path(folder)

    if not root.exists():
        raise FileNotFoundError(f"Folder does not exist: {root}")

    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    # Normalize extensions to lowercase and ensure they start with "."
    extensions = {
        ext.lower() if ext.startswith(".") else f".{ext.lower()}"
        for ext in file_type
    }

    if flg_recursive:
        candidates = root.rglob("*")
    else:
        candidates = root.glob("*")

    return [
        path
        for path in candidates
        if path.is_file()
        and path.suffix.lower() in extensions
    ]

def get_excel_data(folder: str):
    ls_excel = gather_files(folder, ['xlsx'])
    for excel in ls_excel:
        try:
            _m = MonthRecord(excel)
            print(_m.name, _m.sum)
        except:
            pass
    pass


if __name__ == '__main__':
    path = r'record'

    # ls = gather_files(path, file_type=['xlsx'])
    # print(len(ls))
    # for i in range(0, 5):
    #     print(ls[i])

    get_excel_data(path)

