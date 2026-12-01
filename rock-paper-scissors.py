import random

#options = [rock, paper, scissors]

computer = random.choice(["rock", "paper", "scissors"])


player = str(input("rock, paper or scissors: "))

print(f"Computer chooses: {computer} ")

if player == "rock" and computer == "scissors":
    print ("You win!")

elif player =="paper" and computer == "rock":
    print ("You win")

elif player == "scissors" and computer == "paper":
    print ("You win")

elif player == computer:
    print ("It's a tie!")   
     

else:
    print ("computer wins!")    


