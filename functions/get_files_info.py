import os
from google.genai import types

def get_files_info(working_directory, directory=None):
    base_wd = os.path.abspath(working_directory)
    raw_dir = directory if directory is not None else "."
    target = os.path.normpath(os.path.join(base_wd, raw_dir))

    try:
        if not os.path.commonpath([base_wd, target]).startswith(base_wd):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except ValueError:
        return f'Error: Invalid path comparison between base and target'

    if not os.path.exists(target):
        return f'Error: Path "{directory}" does not exist'
    if not os.path.isdir(target):
        return f'Error: "{directory}" is not a directory'

    try:
        contents = os.listdir(target)
    except PermissionError:
        return f'Error: Permission denied accessing "{directory}"'
    except OSError as e:
        return f'Error: Cannot list contents of "{directory}": {str(e)}'

    content_details = []
    for path in contents:
        full_path = os.path.join(target,path)
        name = os.path.basename(full_path)
        try:
            size = os.path.getsize(full_path)
        except OSError:
            size = -1
            f"Error: {OSError.strerror}. File: {OSError.filename}"
        content_details.append(f'- {name}: file_size={size} bytes, is_dir={os.path.isdir(full_path)}')
    return "\n".join(content_details)

schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "directory": types.Schema(
                    type=types.Type.STRING,
                    description="Directory path to list files from, relative to the working directory (default is the working directory itself) and the root could be called with '.'"
                )
            },
        )
    )