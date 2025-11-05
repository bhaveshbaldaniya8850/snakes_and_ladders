import random as rand
import pandas as pd
players = ["player_1", "player_2", "player_3", "player_4"]
rand.randint(1, 5)
grid_size = int(input("Enter grid size: "))
grid = grid_size * grid_size
player_positions = {player: [] for player in players}
dice_rolls_history = {player: [] for player in players}
winning_player = None
winning_position = grid
def roll_dice():
    return rand.randint(1, 6)
print(player_positions)
def move_player(player, roll):
    current_position = player_positions[player][-1] if player_positions[player] else 0
    new_position = current_position + roll
    dice_rolls_history[player].append(roll)
    if new_position <= grid:
        player_positions[player].append(new_position)
        print(f"{player} moves to {new_position}")
        if new_position == winning_position:
            print(f"{player} wins!")
            return True
    else:
        print(f"{player} cannot move, needs exact roll to reach {grid}")
        player_positions[player].append(player_positions[player][-1] if player_positions[player] else 0)
    return False
for i in range(1000):
    for player in players:
        roll = roll_dice()
        print(f"{player} rolled a {roll}")
        if move_player(player, roll):
            winning_player = player
            break
    if winning_player:
        break

dict_list = []
import pandas as pd
dict_list = []
for player in players:
    player_dict = {
        "Players": player,
        "Dice Roll History": dice_rolls_history[player],
        "Positions History": player_positions[player]
    }
    dict_list.append(player_dict)
play_result = pd.DataFrame(dict_list)
play_result["Win Status"] = play_result['Positions History'].apply(lambda x: 1 if x and x[-1] == grid else 0)
print(f"Total Players = {len(players)} \nGrid Size = {grid_size} \n{play_result.to_string()}")

print(f"Winning Player: {winning_player}")