choice=int(input("Enter menu choice: "))
match(choice):
    case 1:
        print("New Ticket")
    case 2: 
        print("Cancel Ticket")
    case 3:
        print("View Ticket")
    case _:
        print("Invalid choice")
