n=int(input("Enter a number: "))
for i in range (1,101):
     if(i==n):
          break
     if(i%5!=0):
         print(i)