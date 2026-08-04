from functions.write_file import write_file

TESTS = [
    ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    ("calculator", "/tmp/temp.txt", "this should not be allowed")
]

for work_dir, path, content in TESTS:
    print(write_file(work_dir, path, content))
