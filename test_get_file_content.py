from functions.get_file_content import get_file_content
string_out = get_file_content("calculator", "lorem.txt")
print(f'Length: {len(string_out)}, End: {string_out[-50:]}')
print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))