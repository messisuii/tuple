tuple1 = (4,3,2,2,-1,18)
tuple2 = (2,4,8,8,3,2,9)

list1 = list(tuple1)
list2 = list(tuple2)
result = 1
for i in list1:
    result = i*result

print(result)
product = 1
for i in list2:
    product = i*product
print(product)
    
