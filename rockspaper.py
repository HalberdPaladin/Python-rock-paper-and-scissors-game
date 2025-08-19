import random

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("type Rock/Paper/Scissors or q to quit: ").lower()
    if user_input == 'q':
        break

    if user_input not in options:
        print("not a valid answer. Type again.")
        continue

    random_number =random.randint(0,2)

    computer_pick = options[random_number]

    print('computer picked', computer_pick)

    # for user wins
    if user_input == 'rock' and computer_pick =='scissors':
        print('One point to the player')
        user_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    if user_input == 'scissors' and computer_pick =='paper':
        print('One point to the player')
        user_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    if user_input == 'paper' and computer_pick =='rock':
        print('One point to the player')
        user_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    # for computer wins

    if user_input == 'rock' and computer_pick =='paper':
        print('One point to Computer')
        computer_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    if user_input == 'paper' and computer_pick =='scissors':
        print('One point to Computer')
        computer_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    if user_input == 'scissors' and computer_pick =='rock':
        print('One point to Computer')
        computer_wins += 1
        print('scores:')
        print(user_wins)
        print(computer_wins)
        continue

    # for draw

    if user_input == computer_pick:
        print('It is a draw. no points are given')
        print('scores: ')
        print(user_wins)
        print(computer_wins)
        continue