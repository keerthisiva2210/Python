list=[1,2,3,4,5]
listEven=[]
listOdd=[]
print("List= ",list)
for num in list:
    if num % 2 == 0:
        listEven.append(num)
    else:
        listOdd.append(num)
print("Even list= ",listEven)
print("Odd list= ",listOdd)