def determine_winner(p1, p2):
    match (p1, p2):
        case ("rock", "scissors") | ("scissors", "paper") | ("paper", "rock"):
            return f"{name1} wins!"
        case ("scissors", "rock") | ("paper", "scissors") | ("rock", "paper"):
            return f"{name2} wins!"
        case _:
            return "It's a tie!"

name1 = input("Hello player one, what is your name?").strip().title()
name2 = input("Hello player two, what is your name?").strip().title()

p1 = input(f"{name1} pick rock, paper or scissors:").strip().lower()
p2 = input(f"{name2} pick rock, paper or scissors:").strip().lower()

while p1 not in ["rock", "paper", "scissors"] or p2 not in ["rock", "paper", "scissors"]:
    print("Invalid input. Please try again.")
    p1 = input(f"{name1} pick rock, paper or scissors:").strip().lower()
    p2 = input(f"{name2} pick rock, paper or scissors:").strip().lower()

print(determine_winner(p1, p2))
