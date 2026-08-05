schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a file within the working directory, creating parent directories as needed and overwriting any existing content. Fails if the target path is points to a directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file to write to, relative to the working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "The content to write into the file, overwriting any existing content.",
                },
            },
        },
    },
}



from functions.utils import get_validated_path
import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        target_dir = get_validated_path(working_directory, file_path)
    
    except ValueError:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        parent_dir = os.path.dirname(target_dir)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {e}"
