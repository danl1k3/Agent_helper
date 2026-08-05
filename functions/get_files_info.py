schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

import os
from functions.utils import get_validated_path

def print_directory_info(path: str) -> str:

    list_dir = os.listdir(path)
    dirs: list[str] = []

    for dir in list_dir:

        dir_path = os.path.join(path, dir)
        dirs.append(f"- {dir}: file_size={os.path.getsize(dir_path)} bytes, is_dir={os.path.isdir(dir_path)}")

    return '\n'.join(dirs)


def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    try:
        target_dir = get_validated_path(working_directory, directory)
        print('target dir:', target_dir)
        
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        return print_directory_info(target_dir)
    
    except ValueError:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    except Exception as e:
        return f"Error: {e}"

