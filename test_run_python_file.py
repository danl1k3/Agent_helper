from functions.run_python_file import run_python_file

TESTS = [
    ("calculator", "main.py", None),
    ("calculator", "main.py", ["3 + 5"]),
    ("calculator", "tests.py", None),
    ("calculator", "../main.py", None),
    ("calculator", "nonexistent.py", None),
    ("calculator", "lorem.txt", None)
]

for work_dir, file, args in TESTS:
    print("File: ",file)
    print(run_python_file(work_dir, file, args))

