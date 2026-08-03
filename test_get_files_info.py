from functions.get_files_info import get_files_info

test_cases = [
    ("Result for current directory:", "calculator", "."),
    ("Result for 'pkg' directory:", "calculator", "pkg"),
    ("Result for '/bin' directory:", "calculator", "/bin"),
    ("Result for '../' directory:", "calculator", "../"),
]

if __name__ == "__main__":
    for label, working_dir, target in test_cases:
        print(label)
        print(get_files_info(working_dir, target))
