import os

def print_directory_info(path: str) -> str:

    list_dir = os.listdir(path)
    dirs: list[str] = []

    for dir in list_dir:

        dir_path = os.path.join(path, dir)
        dirs.append(f"- {dir}: file_size={os.path.getsize(dir_path)} bytes, is_dir={os.path.isdir(dir_path)}")

    return '\n'.join(dirs)


def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            return print_directory_info(target_dir)
        else:
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f'Error: Error while trying to access directory: {e}'

