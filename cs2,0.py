def main():
    x = int(input("Pick a number"))

    match is_even(x):
        case True: print(f"{x} is even")
        case _: print(f"{x} is odd")

def is_even(n):
    return True if n % 2 == 0 else False

main()
