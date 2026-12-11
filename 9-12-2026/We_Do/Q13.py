visitor=int(input("Enter the number of waiting visitors: "))
counters=int(input("Enter the number of open counters: "))
if(visitor>=10):
    print("Open another counter")
    if(counters==0):
     print("Call a supervisor")
else:
    print("No action needed")
