computer_games = [
   "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
   "League of Legends", "Valorant", "Grand Theft Auto V", 
   "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

sort = sorted(computer_games)

count = 0
number = 1
while count < len(sort):
    print(f"{number}. {sort[count]}")
    count += 1
    number += 1
