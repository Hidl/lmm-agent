from google.genai import types

def get_file_content(working_directory, file_path):
    import os
    from config import MAX_CHARACTERS

    try:
        abs_path = os.path.abspath(working_directory)
        path = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, path]) == abs_path

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(path):
            return f'Error: File not found or is not a regular file: "{file_path}"'


        with open(path, "r", encoding="utf-8") as file:
            content = file.read(MAX_CHARACTERS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'

    except Exception as e:
        return f"Error: {str(e)}"

    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a specified file, truncated to a maximum number of characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from",
            ),
        },
    ),
)