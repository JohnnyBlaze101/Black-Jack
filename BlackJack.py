from art import logo
import random

print(logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# Initialising Data Types
player_deck = []
dealer_deck = []

def sum_checker():
    """Checks the sum of the player's hand and also replaces the aces if value exceeds"""
    if sum(player_deck) > 21:
        if 11 in player_deck:
            idx = player_deck.index(11)
            player_deck[idx] = 1
            print("Your hand exceeded 21, One ace replaced")
            sum_checker()
    return

def result():
    """Compares the final hands of both parties"""
    # Printing final hands
    print(f"Your final hand: {player_deck}, final score: {sum(player_deck)}")
    print(f"Computer's final hand: {dealer_deck}, final score: {sum(dealer_deck)}")

    # Comparing hands
    if sum(player_deck) > 21:
        print("Game Over ☠️")
    elif sum(dealer_deck) > 21:
        print("player win 🥂")
    elif sum(dealer_deck) > sum(player_deck):
        print("Game Over ☠️")
    elif sum(dealer_deck) < sum(player_deck):
        print("player win 🥂")
    else:
        print("Draw 🫢")

    return

def blackjack():
    # Draw the second card
    player_deck.append(random.choice(cards))

    # Check if more than 21 and replace ace if it has one
    sum_checker()

    # Print the current hand
    print(f"Your cards: {player_deck}, current score: {sum(player_deck)}")
    print(f"Computer's first card: {dealer_deck}")

    # Ask if wanna continue further if the player's hand allows
    if sum(player_deck) <= 21:
        conf = input("Type 'y' to get another card, type 'n' to pass: ").lower()
        if conf == 'y':
            blackjack()
        elif conf == 'n':
            while sum(dealer_deck) < 17:
                dealer_deck.append(random.choice(cards))
            result()
    else:
        result()
    return

while True:
    # Give Cards
    player_deck.append(random.choice(cards))
    dealer_deck.append(random.choice(cards))

    blackjack()

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        break

    player_deck.clear()
    dealer_deck.clear()