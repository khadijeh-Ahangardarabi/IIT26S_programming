
import random
random.seed(1234)


def displayChoice(name: str, choice: int) -> None:
    choices = ["rock", "paper", "scissors"]

    rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

    paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

    scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

    pictures = [rock, paper, scissors]

    print("#" * 25)
    print("{} chose {}.".format(name, choices[choice - 1]))
    print(pictures[choice - 1])


def playRound(player_name: str, player_choice: int) -> str:
    choices = ["rock", "paper", "scissors"]

    bot_choice = random.randint(1, 3)

    print("Rock! Paper! Scissors! Shoot!\n")

    displayChoice(player_name, player_choice)

    displayChoice("RPS-3PO", bot_choice)

    print("#" * 25)

    if player_choice == bot_choice:
        print("Draw! Both players chose {}.".format(
            choices[player_choice - 1]
        ))
        return "draw"

    elif (player_choice == 1 and bot_choice == 3) or \
         (player_choice == 2 and bot_choice == 1) or \
         (player_choice == 3 and bot_choice == 2):

        print("{} {} beats RPS-3PO {}.".format(
            player_name,
            choices[player_choice - 1],
            choices[bot_choice - 1]
        ))

        return "win"

    else:
        print("RPS-3PO {} beats {} {}.".format(
            choices[bot_choice - 1],
            player_name,
            choices[player_choice - 1]
        ))

        return "loss"


def main() -> None:
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")

    player_name = input("Insert player name: ")

    print("Welcome {}!".format(player_name))
    print("Your opponent is RPS-3PO.")
    print("Game starts...")

    player_wins = 0
    player_losses = 0
    player_draws = 0

    bot_wins = 0
    bot_losses = 0
    bot_draws = 0

    while True:
        print("\nOptions:")
        print("1 - Rock")
        print("2 - Paper")
        print("3 - Scissors")
        print("0 - Quit game")

        choice = int(input("Your choice: "))

        if choice == 0:
            break

        if choice < 1 or choice > 3:
            print("Invalid choice. Try again.")
        else:
            result = playRound(player_name, choice)

            if result == "win":
                player_wins += 1
                bot_losses += 1

            elif result == "loss":
                player_losses += 1
                bot_wins += 1

            else:
                player_draws += 1
                bot_draws += 1

    print("\nResults:")
    print("{} - wins ({}), losses ({}), draws ({})".format(
        player_name, player_wins, player_losses, player_draws
    ))

    print("RPS-3PO - wins ({}), losses ({}), draws ({})".format(
        bot_wins, bot_losses, bot_draws
    ))

    print("\nProgram ending.")


main()
