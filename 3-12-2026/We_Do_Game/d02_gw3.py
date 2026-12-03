"""
Day 2-->Qn3

This Program print Game Title followed by Slogan and

Read the first player and Second player name and confirm both names

Initially set the position of Player as 0

Read player die value from 1 to 6 and confirm the value

"""
#Program Starts

game_title="""Snakes and Ladders
Two players race to square 100"""
print(game_title)
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_position=0
player_die_value=int(input("Enter player die[1-6]: "))
print("Player roll: ",player_die_value)

#Program Ends