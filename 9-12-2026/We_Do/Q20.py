TurnValue=0
player1Position=0
player2Position=0
gameWon=0

dieValue=input("Enter the die value: ")

while(gameWon==0):
 
 if TurnValue%2==0:
    print("Player 1 turn")

    if player1Position==0:
        if dieValue==1:
            player1Position=1

    if player1Position==100:
       gameWon=1

    TurnValue=TurnValue+1

 elif TurnValue%2!=0:
    print("Player 2 turn")
    TurnValue=TurnValue+1






 
 
