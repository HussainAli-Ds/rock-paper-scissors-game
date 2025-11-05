import time
import random
from colorama import Fore, Style, Back, init
init(autoreset=True)


# Function to Greet User:
def user_name(name):
   print(Fore.YELLOW + Back.BLACK + f"\n{name}," + Fore.CYAN + Back.BLACK + "Let's play Rock, Paper, Scissors game!😄. ")
   time.sleep(0.6)
   print(Fore.LIGHTBLUE_EX + Back.BLACK + "I have made my choice😏.")
   time.sleep(0.6)
   print(Fore.BLUE + Back.BLACK + "Can you beat me🤔?")
   time.sleep(0.6)
   print(Fore.LIGHTWHITE_EX + Back.BLACK + "Let's find out!😎\n")


# progress Bar function:
def progress_bar(total):
   for i in range(total + 1):
      bar = "🔵" * i + "⚪" * (total-i)
      percent = int((i / total) * 100)
      print(f"\rLoading: {bar} {percent}%", end="")
      time.sleep(0.3)



# Function to save Name, Wins and Loses:
def update_score(name, result):
    data = r"F:\01_Main Projects\03_ROCK,Paper,Scissors_data.txt"
    updated = False
    lines = []
    try:
        with open(data, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        pass
    for i in range(len(lines)):
        if lines[i].startswith(f"Player: {name}"):
            parts = lines[i].strip().split(" | ")
            wins = int(parts[1].split(": ")[1])
            loses = int(parts[2].split(": ")[1])
            if result == "win":
                wins += 1
            elif result == "lose":
                loses += 1
            lines[i] = f"Player: {name} | Wins: {wins} | Loses: {loses}\n"
            updated = True
    if not updated:
        if result == "win":
            lines.append(f"Player: {name} | Wins: 1 | Loses: 0\n")
        elif result == "lose":
            lines.append(f"Player: {name} | Wins: 0 | Loses: 1\n")
    with open(data, "w") as file:
        file.writelines(lines)


# Function to show stats:
def show_stats(name):
    data = r"F:\01_Main Projects\03_ROCK,Paper,Scissors_data.txt"
    try:
        with open(data, "r") as file:
            for line in file:
                if line.startswith(f"Player: {name}"):
                    print(Fore.LIGHTMAGENTA_EX + Back.BLACK + "📊 Your current stats: " + Fore.LIGHTWHITE_EX + line.strip())
                    break
    except FileNotFoundError:
        print(Fore.RED + "No stats found yet.")


# Main Game Logic:
progress_bar(10)
print("\n")
print("_____________________________________________________________")
print(Fore.RED + Back.YELLOW + Style.BRIGHT + "|Welcome! To The Game|".center(61))
print("_____________________________________________________________")

name = input(Fore.GREEN + Back.BLACK + "Enter your name😃: ").capitalize()
user_name(name)
time.sleep(0.8)

while True:
 choices = ["Rock", "Paper", "Scissors"]
 computer = random.choice(choices)
 user_choice = input(Fore.CYAN + Back.BLACK + "Enter your choice😀: ").capitalize()
 print(Fore.LIGHTGREEN_EX + Back.BLACK + f"Computer choice😜:"+Fore.LIGHTWHITE_EX + Back.BLACK  + f" {computer}")
 time.sleep(0.8)
 if user_choice == computer:
     print(Fore.MAGENTA + Back.BLACK + "It's a tie!")
     time.sleep(0.8)
     continue
 if(user_choice == "Rock" and computer == "Scissors"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You win🥳!"+ Fore.LIGHTCYAN_EX + Back.BLACK +" 🪨 Rock beats Scissors")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "win")
     show_stats(name)
     time.sleep(0.8)
 elif(user_choice == "Rock" and computer == "Paper"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You lose🤣!"+ Fore.LIGHTWHITE_EX + Back.BLACK +" 📄 Paper beats Rock")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "lose")
     show_stats(name)
     time.sleep(0.8)
 elif(user_choice == "Paper" and computer == "Rock"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You win🥳!"+ Fore.LIGHTWHITE_EX + Back.BLACK + " 📄 Paper beats Rock")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "win")
     show_stats(name)
     time.sleep(0.8)
 elif(user_choice == "Paper" and computer == "Scissors"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You lose🤣!"+ Fore.LIGHTWHITE_EX + Back.BLACK + " ✂️ Scissors beats Paper")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "lose")
     show_stats(name)
     time.sleep(0.8)
 elif(user_choice == "Scissors" and computer == "Paper"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You win🥳!"+ Fore.LIGHTWHITE_EX + Back.BLACK + " ✂️ Scissors beats Paper")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "win")
     show_stats(name)
     time.sleep(0.8)
 elif(user_choice == "Scissors" and computer == "Rock"):
     print(Fore.LIGHTBLUE_EX + Back.BLACK + "You lose🤣!"+ Fore.LIGHTWHITE_EX + Back.BLACK + " 🪨 Rock beats Scissors")
     print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Results ------")
     update_score(name, "lose")
     show_stats(name)
     time.sleep(0.8)
 try:
    print(Fore.LIGHTYELLOW_EX + Back.BLACK + "\n------ Restart Choice ------")
    rstart_game = input(Fore.LIGHTRED_EX + Back.BLACK + "Do you want to play again? (yes/no): ").lower()
 except ValueError:
    print(Fore.LIGHTRED_EX + Back.BLACK + "⚠️Invalid input! Please enter 'yes' or 'no'.\n")
    continue
 if rstart_game == "yes":
     print(Fore.MAGENTA + Back.BLACK + "\n------New Game------")
     time.sleep(0.8)
     continue
 else:
     print(Fore.CYAN + Back.BLACK + "\nThank you for playing! Goodbye!👋😄\n")
     print(Fore.YELLOW + Back.BLACK + "_____________________________________________________________________")
     print(Fore.LIGHTCYAN_EX + Back.BLACK + "👋 Game session ended. Your progress is saved. See you next time! 😄")
     print(Fore.YELLOW + Back.BLACK + "_____________________________________________________________________")
     break