# Rock Paper Scissors Game
#FINISHED FIRST SMALL PROJECT "1/23/2026 to 1/27/2026"
import random

print("=================== Rock Paper Scissors ===================")
print("1. Rock ✊")
print("2. Paper ✋")
print("3. Scissors ✌️")
hand = int(input("Enter your hand (1-3): "))

if hand == 1:
    hand = 'rock ✊'
    print("You chose: ✊")

elif hand == 2:
    hand = 'paper ✋'
    print("You chose: ✋")

elif hand == 3:
    hand = 'scissors ✌️'
    print("You chose: ✌️")



action = ['rock ✊', 'paper ✋', 'scissors ✌️']

computer = random.choice(action)

if hand == 'rock ✊' and computer == 'paper ✋':
    print("The computer wins!")
elif hand == 'rock ✊' and computer == 'scissors ✌️':
    print("You win!")

elif hand == 'paper ✋' and computer == 'scissors ✌️':
    print("The computer wins!")
elif hand == "paper ✋" and computer == "rock ✊":
    print("You Win!")

elif hand == "scissors ✌️" and computer == "rock ✊":
    print("The computer wins!")
elif hand == "scissors ✌️" and computer == "paper ✋":
    print("You Win!")
elif hand == computer:
    print("It's a tie!")

print(f"The computer chose: {computer}")





