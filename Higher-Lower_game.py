# todo: game data - list with dictionary
# todo: if they get it wrong ("Sorry, that's wrong. Final score: final score")
# todo: add final score together
# todo: current score at the top

import art
import game_data
import random

print(art.logo)

def higher_or_lower(a, b):
    if a['follower_count'] > b['follower_count']:
        return "A"
    else:
        return "B"


def higher_lower_game():
    score = 0
    game_running = True

    # initial random items
    item1 = random.choice(game_data.data)
    item2 = random.choice(game_data.data)
    while item2 == item1:
        item2 = random.choice(game_data.data)

    while game_running:
        # show current score at the top
        print(f"\nCurrent score: {score}")
        print(f"Compare A: {item1['name']}, {item1['description']}, {item1['country']}")
        print(art.vs)
        print(f"Against B: {item2['name']}, {item2['description']}, {item2['country']}")

        guess = input("Who has more followers? Type 'A' or 'B': ").upper()
        correct = higher_or_lower(item1, item2)

        if guess == correct:
            score += 1
            print(f"Correct! Your current score is {score}")

            # B becomes new A, generate new B
            item1 = item2
            item2 = random.choice(game_data.data)
            while item2 == item1:
                item2 = random.choice(game_data.data)
        else:
            print("Wrong! Game Over.")
            print(f"Final Score: {score}")
            game_running = False


higher_lower_game()