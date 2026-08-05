schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a PYTHON file specified in file_path located within working directory, also can add a args to the executable prompt. When args not specified runs specified python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file you want to write, relative to working_directory",
                },
                "args": {
                    "type": "list[str] | None",
                    "description": "Parameter is an optional list of extra command-line arguments (or None if there aren't any) that get appended to the command before it's executed",
                },
            },
        },
    },
}


from functions.utils import get_validated_path
import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
    ) -> str:
    try:
        target_dir = get_validated_path(working_directory, file_path)
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        absolute_file_path = os.path.abspath(target_dir)
        command = ["python", absolute_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(
                command, 
                cwd=working_directory,
                capture_output=True,
                text=True, 
                timeout=30)
        output = ""
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}"
        if not completed_process.stdout and not completed_process.stderr:
            output += "No output produced"
        else:
            output += f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
        
        return output


    except ValueError:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: executing Python file: {e}"
