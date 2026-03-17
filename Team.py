import random

players = ["Aman", "Rahul", "Neha", "Riya", "Karan", "Simran"]

random.shuffle(players)

team1 = players[:3]
team2 = players[3:]

print("Team 1:", team1)
print("Team 2:", team2)
