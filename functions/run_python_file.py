def run_python_file(working_directory, file_path, args=None):
    import os
    import subprocess
    
    try:
        abs_path = os.path.abspath(working_directory)
        path = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, path]) == abs_path

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", path]
        if args:
            command.extend(args)

        subprocess_result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=abs_path,
            timeout=30
        )

        if subprocess_result.returncode != 0:
            return f"Process exited with code {subprocess_result.returncode}"
        if not subprocess_result.stdout.strip() and not subprocess_result.stderr.strip():
            return "No output produced"
        return "STDOUT: " + subprocess_result.stdout + " STDERR: " + subprocess_result.stderr

    except Exception as e:
        return f"Error: {str(e)}"

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified Python file with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to pass to the Python file",
            ),
        },
    ),
)