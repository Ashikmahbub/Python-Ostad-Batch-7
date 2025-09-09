a ={"rahim":1,"karim":2,"abdul":3}
 

for k,v in a.items():
    print(f"key name: {k} values : {v}")
    

print("---------")

a = [1,2,3]
b = ["mango","banana","apple"]
print(dict(zip(a,b)))


numbers = list (range(0,11))

result = {i : "Even" if i %2 ==0 else "Odd" for i in numbers}
print(result)