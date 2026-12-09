n=int(input("Enter a value: "))
rem=0
while(n!=0):
    rem+=n%10
    n=n//10
print(rem)
