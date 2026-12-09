import random

con_history = []

choices = ["rock", "paper", "scissors"]
print("Welcome to Rock, Paper, Scissors! \nIf you want to see the conversation history type ;history; \nIf you want the conversation history to be deleted type ;reset; \nIf you want to exit type ;exit;")
while True:
    ai_choise = random.choice(choices)
    player_choise = input(" Rock, Paper or Scissors: ").lower()
    
    if player_choise == "reset":
        con_history.clear()
        print(f"All conversation history cleared.")
    
    elif player_choise == "history":
        if len(con_history) == 0:
            print("No history yet.")
        else:
            for num, game in enumerate(con_history, 1):
                print(num, game)

    elif player_choise == "exit":
        print("You are too scared arent you? Bye Bye scaredy cat")
        break
    
    elif player_choise == ai_choise:
        print("The Ai chose", ai_choise, "and you chose", player_choise)
        print("It's a tie!")
        con_history.append(f"You: {player_choise} | AI: {ai_choise} | Tie")
    
    elif player_choise == "rock" and ai_choise == "paper" or player_choise == "scissors" and ai_choise == "rock" or player_choise == "paper" and ai_choise == "scissors":
        print("The Ai chose", ai_choise, "and you chose", player_choise)
        print(f"You lost!")
        con_history.append(f"You: {player_choise} | AI: {ai_choise} | Lost")
        
    elif player_choise == "rock" and ai_choise == "scissors" or player_choise == "paper" and ai_choise == "rock" or player_choise == "scissors" and ai_choise == "paper":
        print("The Ai chose", ai_choise, "and you chose", player_choise)
        print(f"You won!")
        con_history.append(f"You: {player_choise} | AI: {ai_choise} | Won")
    
    else:
        print("Give a proper input!")
    
    