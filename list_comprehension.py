a  = [1,20,23,24,26,90]
result = []
for i in a:
    if i % 2 == 0:
        result.append(i)
print(result)
new_result =[i for i in a if i%2 ==0 ]
print(new_result)


b = [1,2,3,4,5]
prime_number = [i for i in b if i%i ]