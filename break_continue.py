a = [1,2,3,"a"]

for i in a:
    if type(i) == str:
        break
    else:
        print(i)