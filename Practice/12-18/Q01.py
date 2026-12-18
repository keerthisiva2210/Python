list=[1,2,3,4,5]
try:
    a=int(input("a= "))
    b=int(input("b= "))
    c=float(a/b)
    print(f"Result= {c:2f}")
    print(list[3])
except ZeroDivisionError:
    print("cannot divide by 0")
except IndexError:
    print("Out of range")
except ValueError:
    print("Invalid value")
else:
    print("No exception")
finally:
    print("End")

   
