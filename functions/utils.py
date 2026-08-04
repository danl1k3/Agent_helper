import os

def get_validated_path(working_directory: str, file_path: str) -> str:
    working_dir_abs: str = os.path.abspath(working_directory)
    if os.path.isabs(file_path):
        raise ValueError(f'Cannot access "{file_path}" as it is outside the permitted working directory')
    target_dir: str = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
    if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
        raise ValueError(f'Cannot access "{file_path}" as it is outside the permitted working directory')
    return target_dir
