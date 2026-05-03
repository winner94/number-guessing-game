import random as r
import json as j

def draw_number(level):
    if level == 1:
        number = r.randint(1, 50)
    elif level == 2:
        number = r.randint(1, 200)
    else:
        number = r.randint(1, 1000)
    return number

def guess_number(level):
    limits = { 1 : 50, 2 : 200, 3 : 1000}
    max_val = limits[level]
    
    while True:
        try:
            guess = int(input(f"Guess number (1-{max_val}): "))
            if 1 <= guess <= max_val:
                return guess
            print("Out of range. Try again.")
        except ValueError:
            print("Character found, enter number.")   

def save_best_score(tries):
    with open("score.json", "w") as f:
        j.dump(tries, f)

def compare_guess_with_drawn_number(drawn, guess):
    if drawn == guess:
        return True
    
    diff = guess - drawn
    if guess < drawn and abs(diff) < 10:
        print("too small. hot.")
    elif guess < drawn and  abs(diff) >= 10:
        print("too small. cold.")
    elif guess > drawn and abs(diff) < 10:
        print("too big. hot.")
    else:
        print("too big. cold.")
    
    return False

def compare_to_best_score(tries):
    try:
        with open("score.json", "r") as f:
            best_score = j.load(f)
    except FileNotFoundError:
        return True
    
    if tries < best_score:
        return True
    return False

def main():
    tries = 0

    print("^^^^^ Guessing number game ^^^^^")
    print(
        "Choose difficulty level:\n" \
        "1. Easy (1-50)\n" \
        "2. Medium (1-200)\n" \
        "3. Hard (1-1000)\n")
    while True:
        try:
            lvl = int(input("Enter level (1-3): "))
            if 1 <= lvl <= 3:
                break
            else:
                print("Level out of range. Try again")
        except ValueError:
            print("Wrong character found. Try again")

    drawn_number = draw_number(lvl)
    while True:
        num = guess_number(lvl)
        tries +=1
        if compare_guess_with_drawn_number(drawn_number, num):
            print(f"You won in {tries}!")            
            break
    if compare_to_best_score(tries):
        print("Saving your score as the best ever!")
        save_best_score(tries)

if __name__ == "__main__":
    main()