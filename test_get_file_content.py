from functions.get_file_content import get_file_content

TESTS = [
    ("calculator", "lorem.txt"),
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py")
    ]

for work_dir, file in TESTS:
    print('file: ', file)
    result = get_file_content(work_dir, file)
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    if file == "lorem.txt":
        print(result[:100])
    print(result)
