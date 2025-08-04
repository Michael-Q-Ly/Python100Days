"""
Blackjack against a computer Game

Rules:
* Deal both user and computer a starting hand of 2 random card values.
* Detect when computer or user has a blackjack. (Ace + 10 value card).
* If computer gets blackjack, then the user loses (even if the user also has a
  blackjack). If the user gets a blackjack, then they win (unless the computer
  also has a blackjack).
* Calculate the user's and computer's scores based on their card values.
* If an ace is drawn, count it as 11. But if the total goes over 21, count
  the ace as 1 instead.
* Reveal computer's first card to the user.
* Game ends immediately when user score goes over 21 or if the user or
  computer gets a blackjack.
* Ask the user if they want to get another card.
* Once the user is done and no longer wants to draw any more cards, let the computer
  play. The computer should keep drawing cards unless their score goes over 16.
* Compare user and computer scores and see if it's a win, loss, or draw.
* Print out the player's and computer's final hand and their scores at the end of
  the game.
* After the game ends, ask the user if they'd like to play again. Clear the
  console for a fresh start.
"""
import art
import random

BLACK_JACK = 21

cards = {
        'Two':   2,
        'Three': 3,
        'Four':  4,
        'Five':  5,
        'Six':   6,
        'Seven': 7,
        'Eight': 8,
        'Nine':  9,
        'Jack':  10,
        'Queen': 10,
        'King':  10,
        'Ace':   11,
}

def request_game():
    """Request if the user would like to play Blackjack"""
    request = input("Would you like to play Blackjack (y/N)? ").lower()
    if request in ("y", "yes"):
        print("Of course you do, you gambling addict. You ran this script!")
        print(art.logo)
    else:
        print("Okay, have fun being poor!")


def deal_cards():
    """
    Deal two cards at the start of the game
    """
    hand = []
    for i in range(0,2):
        hand.append(random.choice(list(cards.keys())))
    return hand


def print_player_hand(hand):
    """
    Print's the player's current hand
    """
    print(f"Your hand: {hand}")


def get_points(hand):
    """
    Calculates the points in a hand
    """
    search_ace = "Ace"
    num_aces = 0
    points = 0
    found_ace = False
    if search_ace in hand:
        found_ace = True

    for card in hand:
        points += cards[card]

    if points > BLACK_JACK and found_ace == True:
        points -= num_aces * 10
        # TODO: Allow for the condition of multiple aces
    return points


if __name__ == "__main__":
    request_game()

    computer_hand = deal_cards()
    # computer_hand = ["Ace", "Jack"]                       # For Debug
    # computer_hand = ["Ace", "Ace"]
    print(f"Computer's first card: {computer_hand[0]}")
    print_player_hand(computer_hand)                        # For debug

    player_hand = deal_cards()
    print_player_hand(player_hand)

    player_points = get_points(player_hand)
    print(f"Your score:{player_points}")

    computer_points = get_points(computer_hand)             # For debug
    print(f"Computer's score:{computer_points}")

    if get_points(computer_hand) == BLACK_JACK:
        print("The computer wins!")
