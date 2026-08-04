import os

def get_validated_path(working_directory: str, file_path: str) -> str:
    working_dir_abs: str = os.path.abspath(working_directory)
    target_dir: str = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
    if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
        raise ValueError(f'Cannot list "{file_path}" as it is outside the permitted working directory')
    return target_dir
