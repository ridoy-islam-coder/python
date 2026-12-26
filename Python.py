import os
import pathlib



with open('name.txt', 'r') as file:
    content = file.read()
    print(content)


    with open('name.txt', 'a') as file:
        file.write('New content added to the file.\n')
        file.write('This is another line of text.\n')
        file.write('End of the file.\n')
        file.write('This is the last line.\n')


lines=['New content added to the file.\n', 'This is another line of text.\n', 'End of the file.\n', 'This is the last line.\n']

with open('name.txt', 'a') as file:
    file.writelines(lines)

with open('name.txt', 'r') as file:
    content = file.readlines()
    print(content)

if os.path.exists('name.txt'):
    print("File exists successfully.")
else:
    print("File does not exist.")


file_path = pathlib.Path('name.txt')
if file_path.is_file():
    print("File exists successfully.")
print(os.path.abspath('name.txt'))
print(os.path.getsize('name.txt'))

try:
    with open('namll.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")