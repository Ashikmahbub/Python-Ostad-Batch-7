try:
    with open('ashik.txt','r') as f:
         print(f.read())
    print(10/0)

except ZeroDivisionError:
    print('divided by zero is not possible')
except FileNotFoundError:
    print("file not found")
except IndentationError:
    print('Indentation is not correct')
except Exception as e:
    print('some error occurred')
else: 
    print("code executed successfully")
def filecheck(filename):
    if not filename.endswith('.txt'):
        raise  ValueError('Only .txt file is supported')    
    print('validfile')
 

filecheck('maps.py')