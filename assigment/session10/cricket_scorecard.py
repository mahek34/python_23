# **1.**
# \<p>Write 'cricket_scorecard.py' with a tuple \`team_players\` of 11 fictional player names. Use slicing to
#  print the 2 openers, the middle order (positions 3 to 7) and the last 3 players using a negative index, and
#  use indexing to print the captain (first name) and the last name in the tuple. Hint: In a slice the end
#  index is not included.\</p>
# **2.**
# \<p>Add a tuple \`team_runs\` of 11 integers between 0 and 120 to 'cricket_scorecard.py', in the same order
#  as the players. Use a for loop to find the highest score, then use \`team_runs.index(highest)\` to print 
# the top scorer's name from \`team_players\`. Constraint: Do not use \`max()\`.\</p>
# **3.**
# \<p>Add a tuple \`reserves\` of 3 fictional names to 'cricket_scorecard.py' and join it to the players using
#  the + sign to build the tuple \`full_squad\`. Print the squad size with \`len()\` and each name on its own
# line with a for loop.\</p>
# **4.**
# \<p>Finish 'cricket_scorecard.py' by replacing player number 7 with the first reserve: convert \
# `team_players\` to a list, change that item, and convert it back to a tuple. Then print a final scorecard of
#  11 lines as 'name - runs' and the total runs. Paste the output as a comment at the end of the file.
#  Constraint: Do not assign to a tuple index directly.\</p>


# cricket_scorecard.py

# Question 1
team_players = (
    "Aarav", "Vivaan", "Rohan", "Kabir",
    "Arjun", "Dev", "Ishaan", "Yash",
    "Karan", "Rahul", "Aditya"
)

print("Openers:", team_players[:2])
print("Middle Order:", team_players[2:7])
print("Last 3 Players:", team_players[-3:])
print("Captain:", team_players[0])
print("Last Player:", team_players[-1])

# Question 2
team_runs = (45, 78, 32, 105, 67, 21, 56, 89, 12, 8, 4)

highest = team_runs[0]

for runs in team_runs:
    if runs > highest:
        highest = runs

position = team_runs.index(highest)

print("\nHighest Score:", highest)
print("Top Scorer:", team_players[position])

# Question 3
reserves = ("Manav", "Harsh", "Nikhil")

full_squad = team_players + reserves

print("\nSquad Size:", len(full_squad))
print("Full Squad:")

for player in full_squad:
    print(player)

# Question 4
players_list = list(team_players)

players_list[6] = reserves[0]

team_players = tuple(players_list)

print("\nFinal Scorecard:")

total_runs = 0

for i in range(len(team_players)):
    print(team_players[i], "-", team_runs[i])
    total_runs += team_runs[i]

print("Total Runs:", total_runs)


