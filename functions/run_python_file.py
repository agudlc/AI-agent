import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    base_wd = os.path.abspath(working_directory)
    target = os.path.normpath(os.path.join(base_wd, file_path))

    try:
        if not os.path.commonpath([base_wd, target]).startswith(base_wd):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except ValueError:
        return f'Error: Cannot compare directory "{working_directory}" and file "{file_path}"'
    
    if not os.path.exists(target) and not os.path.isfile(target):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not os.path.abspath(target).endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target]

    if args is not None:
        command.extend(args)
    
    try:
        subProcessComplete = subprocess.run(command, cwd=base_wd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        output = ""
        if subProcessComplete.returncode != 0:
            output = f"Process exited with code {subProcessComplete.returncode}"
        if not subProcessComplete.stdout and not subProcessComplete.stderr:
            output += "\n No output produced"
        else:
            output += f"\n STDOUT: {subProcessComplete.stdout}"
            output += f"\n STDERR: {subProcessComplete.stderr}"
        return output
    
    except RuntimeError as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python subprocess in a specified path relative to the working directory, provides the output with STDOUT and STDERR",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File Path of the python file that will run in the subprocess, relative to the working directory(default is the current working directory)"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments that will be append to the running of the specified file"
            )
        },
        required=["file_path"]
    )
)