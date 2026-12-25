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