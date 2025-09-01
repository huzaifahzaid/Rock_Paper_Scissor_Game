
import random

computerScore = 0
yourScore = 0
rounds = 0 

name = ''
name = input("Enter your Name First: ")
print("")
print(f"Welcome, {name}! ")

while True:
    computer = random.choice([1, 2, 3])
    youInp = input("Enter your choice (r, p, s) or (Rock, Paper, Scissor): ")
    youDict = {"r" : 1, "p" : 2, "s" : 3,
            "rock" : 1, "paper" : 2, "scissor" : 3
            }
    reverseDict = { 1 : "r", 2 : "p", 3 : "s",
                1 : "rock", 2 : "paper", 3 : "scissor"
            }
    youOpt = youInp.lower()


    try:
        you = youDict[youOpt]

        rounds += 1
        print(f"\n----- Round {rounds} -----")

        print(f"Computer Choose {reverseDict[computer]}")
        print(f"{name} Choose {reverseDict[you]}")

        if (computer == you):
            print("Its a Draw!")

        else:
            if (computer == 1 and you == 2):
                print(f"{name} Win! \U0001F3C6")
                yourScore = yourScore + 1

            elif (computer == 1 and you == 3):
                print("Computer Win! \U0001F3C6")
                computerScore = computerScore + 1

            elif (computer == 2 and you == 1):
                print("Computer Win! \U0001F3C6")
                computerScore = computerScore + 1

            elif (computer == 2 and you == 3):
                print(f"{name} Win! \U0001F3C6")
                yourScore = yourScore + 1

            elif (computer == 3 and you == 1):
                print(f"{name} Win! \U0001F3C6")
                yourScore = yourScore + 1

            elif (computer == 3 and you == 2):
                print("Computer win! \U0001F3C6")
                computerScore = computerScore + 1

            else:
                print("Something went Wrong! \u26A0")

    except:
        print("You Input the Wrong Character!\nPlease only select within (r, p, s) or (Rock, Paper, Scissor)")

    choice = input("Do You want to Continue the Game(Y/N)? ")
    if choice.lower() != "y":
        print("\nGame Finished 🎮 🏁")
        print(f"Total Rounds Played: {rounds}")
        print(f"Computer Score: {computerScore}")
        print(f"{name} Score: {yourScore}")

        if computerScore > yourScore:
            print("🏆 Final Winner: Computer")
        elif yourScore > computerScore:
            print(f"🏆 Final Winner: {name}")
        else:
            print("🤝 It's a Draw Overall!")
        quit()

