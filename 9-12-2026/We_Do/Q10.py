code=input("Enter code: ")
match(code):
    case "PY":
        print("Python")
    case "JV":
        print("Java")
    case "DB":
        print("Databases")
    case _:
        print("Unknown")