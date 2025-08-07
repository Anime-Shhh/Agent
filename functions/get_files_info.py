import os
from os.path import abspath


def get_files_info(working_dir, dir="."):
    try:
        final_dir = os.path.join(working_dir, dir)
        print(final_dir)

        abs_path = os.path.abspath(final_dir)
        if not abs_path.startswith(working_dir):
            print(
                f'Error: Cannot list "{dir}" as it is outside the permitted working directory'
            )
        if not os.path.isdir(abs_path):
            print(f'Error: "{dir}" is not a directory')

        for file in os.listdir(final_dir):
            full_path = os.path.join(final_dir, file)
            file_size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)
            print(f"- {file}: file_size={file_size} bytes, is_dir={is_dir}")
    except Exception as e:
        return f"Error: {e}"
