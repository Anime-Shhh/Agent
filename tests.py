from functions.get_files_content import get_file_content


print(get_file_content("calculator", "main.py"))
print("New call!!!!!!!!!!!!!!!!!!")
print(get_file_content("calculator", "pkg/calculator.py"))
print("New call!!!!!!!!!!!!!!!!!!")
print(get_file_content("calculator", "/bin/cat"))
print("New call!!!!!!!!!!!!!!!!!!")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
