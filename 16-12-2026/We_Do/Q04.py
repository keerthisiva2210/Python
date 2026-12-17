list=[70,-1,90,70,90,101,85]
newList=[]
for num in list:
    if num >= 0 and num <= 100:
        if num not in newList:
           newList.append(num)
newList.sort()
print("List= ",newList)
print("Largest= ",newList[-1])
print("Runner up= ",newList[-2])
