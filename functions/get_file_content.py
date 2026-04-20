import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    base_wd = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(base_wd, file_path))

    try:
        if not os.path.commonpath([base_wd, target]).startswith(base_wd):
            return f"Error: Cannot read {file_path} as it is outside the permitted working directory"
    except ValueError:
        return f"Error: Invalid path comparison between base and target"
    
    if not os.path.exists(target):
        return f"Error: Path {file_path} doesn't exist"
    elif not os.path.isfile(target):
        return f"Error: Path {file_path} is not a file"

    try:
        with open(target, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f"[...File '{file_path}' truncated at {MAX_CHARS} characters]"
            return file_content_string
    except RuntimeError:
        return f"Error: Error reading the file"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file with a maximum of 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path from where we read the contents, relative to the working directory (default is the working directory itself)"
            )
        },
        required=["file_path"]
    )
)