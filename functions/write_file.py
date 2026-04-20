import os
from google.genai import types

def write_file(working_directory, file_path, content):
    base_wd = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(base_wd, file_path))

    try:
        if not os.path.commonpath([base_wd, target]).startswith(base_wd):
            return f"Error: Cannot write to '{file_path}' as it is outside the permitted working directory"
    except ValueError:
        return f"Error: Directory '{base_wd}' is not comparable with the file '{file_path}'"
    
    if os.path.exists(file_path):
        if os.path.isdir(file_path):
            return f"Error: Cannot write to '{file_path}' as it is a directory"
    
    try:
        if not os.path.dirname(target):
            os.makedirs(target, exist_ok=True)
        with open(target, "w") as f:
            f.write(content)
        
        return f"Successfully wrote to '{file_path}' ({len(content)} characters written)"
    except RuntimeError:
        return F"Error: error trying to write the file '{file_path}'"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the file in the specified file path relative to the working directory, provides a sucess string if it succeded",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the file to write, relative to the working directory(default is the current working directory)"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write in the specified file"
            )
        },
        required=["file_path", "content"]
    )
)