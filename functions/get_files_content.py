import os
from functions.config import MAX_WORD_COUNT


def get_file_content(working_directory, file_path):
    joined_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(joined_path)
    if not full_path.startswith(os.path.abspath(working_directory)):
        print(
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        )

    if not os.path.isfile(full_path):
        print(f'Error: File not found or is not a regular file: "{file_path}"')

    try:
        with open(full_path, "r") as f:
            file_content = f.read(MAX_WORD_COUNT)
            num_read = len(file_content)
            if num_read == MAX_WORD_COUNT:
                file_content += (
                    '\n[...File "{file_path}" truncated at 10000 characters]'
                )
        return file_content
    except Exception as e:
        return f"Error: {e}"
