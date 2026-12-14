"""
Filename: blackjack.py
Author: <Al Gburi, Osamah>
Created: <12/10/2026>
Instructor: Burgess
"""

import time
import random
import math


def lols(money, win):
    start = 0
    cards = ["Ace", 2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King"]
    val = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    dealerhand = []
    hand = []
    totval = 0
    dealval = 0
    print(f"You have {money} dollars left.")
    time.sleep(0.5)
    gamble = float(input("How much would you like to gamble?\n"))
    if gamble > money:
        print("Going all in!")
        gamble = money
        print(gamble, " dollars is your gamble.")
    elif gamble < money:
        print(gamble, " dollars is your gamble.")

    print("The dealer is shuffling, then giving you your starting hand.")

    time.sleep(1)

    while start < 2:
        rand = random.randint(0, 12)
        hand.append(cards[rand])
        totval += val[rand]
        start += 1
    print(*hand, sep=", ")
    if "Ace" in hand:
        print(f"Your hand is {totval}")
        totval += 10
        print(f"or {totval}")
    elif "Ace" not in hand:
        print(f"Your hand is {totval}")


    while totval <= 21:
            choice = input("Would you like to hit or stand?\n")
            if choice == "hit":
                rand = random.randint(0, 12)
                drew = hand.append(cards[rand])
                totval += val[rand]
                print(f"You drew a {cards[rand]}")
                if totval > 21:
                    print("You lost, you went over 21!")
                elif totval < 21:
                    print(*hand, sep=", ")
                    print(f"Your new hand is {totval}")
            elif choice == "stand":
                break


    time.sleep(1)


    print("Dealer is flipping their cards and drawing until they get 17 or above...")


    time.sleep(1)


    while dealval < 17:
        rand = random.randint(0, 12)
        dealerhand.append(cards[rand])
        dealval += val[rand]
    print(*dealerhand, sep=", ")
    print(f"Dealer hand is {dealval}")

    time.sleep(0.75)

    if totval > 21:
        print("You went over 21!")
        money -= gamble/2
        print(f"You have {money} dollars left.")
    elif 21 >= dealval > totval:
        print("Dealer wins!")
        money -= gamble/2
        print(f"You have {money} dollars left.")
    elif 21 < dealval > totval:
        print("You won!")
        win += 1
        money += gamble * (win/1.25)
        print(f"You have {money} dollars left.")
    elif dealval < totval <= 21:
        print("You won!")
        win += 1
        money += gamble * (win/1.25)
        print(f"You have {money} dollars left.")
    return money, win



def main():
    mon = 10
    wins = 0
    print("You are playing Blackjack.")
    running = "y"
    while running == "y":
        mon,wins = lols(mon, wins)
        running = input("Play again? (y/N)\n")

if __name__ == "__main__":
    main()