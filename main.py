
print("===== SPORTS SCORE TRACKER =====")

team1 = input("Enter Team 1: ")
team2 = input("Enter Team 2: ")

score1 = int(input("Enter Team 1 score: "))
score2 = int(input("Enter Team 2 score: "))

print("\n===== FINAL SCORE =====")
print(team1, ":", score1)
print(team2, ":", score2)

if score1 > score2:
    print("Winner:", team1)
elif score2 > score1:
    print("Winner:", team2)
else:
    print("Match Draw!")
