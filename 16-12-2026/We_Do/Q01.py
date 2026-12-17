list=[12,13,10,14,1,72,5]
largest=0
second=0
for num in list:
    if num>largest:
        second=largest
        largest=num
    elif num>second:
        second=num 
print(largest) 
print(second)

        