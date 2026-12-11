count=0
sum=0
while(count>=0):
    i=int(input())
    if(i<0):
      continue
    if(i==0):
      break
    if(i>0):
       count=count+1 
       sum=sum+i   
print("count= ",count)
print("sum= ",sum)
