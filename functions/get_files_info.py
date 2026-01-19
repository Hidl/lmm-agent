import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    
    try: 
        abs_path = os.path.abspath(working_directory)
        path = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, path]) == abs_path
        
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.exists(path):
            return f'Error: "{directory}" is not a directory'
        
        contents = ""
        for item in os.listdir(path):
            file_size = os.path.getsize(os.path.join(path, item))
            is_dir = os.path.isdir(os.path.join(path, item))
            contents = contents + f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
    
    except Exception as e:
        return f"Error: {str(e)}"
    
    return contents

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)