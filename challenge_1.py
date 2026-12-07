p1 = input("Pick rock, paper or scissors:").strip().lower()
p2 = input("Pick rock, paper or scissors:").strip().lower()

def determine_winner(p1, p2):
    match (p1, p2):
        case ("rock", "scissors") | ("scissors", "paper") | ("paper", "rock"):
            return "Player 1 wins!"
        case ("scissors", "rock") | ("paper", "scissors") | ("rock", "paper"):
            return "Player 2 wins!"
        case _:
            return "It's a tie!"

print(determine_winner(p1, p2))

    