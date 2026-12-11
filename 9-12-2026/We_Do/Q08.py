age=int(input("Enter age: "))
badge=int(input("Enter badge flag: "))
match(badge):
    case 0:
         print("Badge required")
         badge=int(input("Enter badge flag: "))
         if(age>=18):
                print("Access granted")
         else:
                print("Age requirement not met")
    case 1:
        if(age>=18):
                print("Access granted")
        else:
                print("Age requirement not met")