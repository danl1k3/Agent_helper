schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Lists full content of file specified in file_path relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file you want to read, relative to working_directory"
                },
            },
        },
    },
}


from functions.utils import get_validated_path
from config import MAX_CHARS
import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        target_file = get_validated_path(working_directory, file_path)
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        content = ""
        with open(target_file, 'r', encoding='utf-8') as f:
            content += f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content        
    
    except ValueError:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    except Exception as e:
        return f"Error: {e}"
