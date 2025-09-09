import functools

nums = [1,23,4,5,24]

sum = functools.reduce(lambda x,y : x+y,nums)
print(sum)