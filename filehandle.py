file = open('sample.txt','r')
print(file.read())


with open('sample.txt','r') as f:
    content = f.read()
    
    print(content)
import os ,pathlib
if os.path.exists('sample.txt'):
    print("file found")
    
file_path = pathlib.Path('sample.txt')
print(file_path.exists())
if file_path.exists():
    print(file_path.absolute())

