n = int(input("Enter N: "))
count = 0
for i in range(n):
    for j in range(n):
        if i != j:
            count += 1
print("Count:", count)