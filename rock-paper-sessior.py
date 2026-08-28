import random

def random_select():
    modes = ['rock', 'paper', 'sessior']
    bot = random.choice(modes)
    return bot

def game(user, bot): 

    print(f'User Choosed : {user}')
    print(f'Bot Choosed : {bot}')

    if user == 'rock' and bot == 'paper':
        print("Bot wins")
    elif user == 'paper' and bot == 'sessior':
        print("Bot wins")
    elif user == 'sessior' and bot == 'rock' :
        print("Bot wins")
    elif user not in ['rock', 'paper', 'sessior']:
        print("Please choose your mode correctly")
    elif bot not in ['rock', 'paper', 'sessior']:
        print("Bot does not choose mode correctly")
    else: 
        print("User wins")

user = input('Choose your mode[rock, paper, sessior] :')
game( user , random_select())