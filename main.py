import random

high_to_low_values = {
    "2": 2,
    "3": 3,
    "4": 4, 
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14,
}

cards = [
    ["2", "♤"], ["3", "♤"], ["4", "♤"], ["5", "♤"], ["6", "♤",], ["7", "♤"], ["8", "♤"], ["9", "♤"], ["10", "♤"], ["J", "♤"], ["Q", "♤"], ["K", "♤"], ["A", "♤"],
    ["2", "♧"], ["3", "♧"], ["4", "♧"], ["5", "♧"], ["6", "♧",], ["7", "♧"], ["8", "♧"], ["9", "♧"], ["10", "♧"], ["J", "♧"], ["Q", "♧"], ["K", "♧"], ["A", "♧"],
    ["2", "♡"], ["3", "♡"], ["4", "♡"], ["5", "♡"], ["6", "♡",], ["7", "♡"], ["8", "♡"], ["9", "♡"], ["10", "♡"], ["J", "♡"], ["Q", "♡"], ["K", "♡"], ["A", "♡"],
    ["2", "♢"], ["3", "♢"], ["4", "♢"], ["5", "♢"], ["6", "♢",], ["7", "♢"], ["8", "♢"], ["9", "♢"], ["10", "♢"], ["J", "♢"], ["Q", "♢"], ["K", "♢"], ["A", "♢"]
]

#shuffles the deck
def shuffle():
    random.shuffle(cards)
    return cards

#creates a player's variables
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.score = 0


class Create_game:
    #creates the data stored for a game
    def __init__(self, deck):
        self.players_name = []
        self.deck = deck
        self.players = []

    #adds the players name and creates a players variables and stores them in an accessable list
    def add_player(self, name):
        self.players_name.append(name)
        self.players.append(Player(name))

#gives each player 26 cards
def war_deal(game):
    player1 = game.players[0]
    player2 = game.players[1]
    for i in range(52):
        if i % 2 == 0:
            card = game.deck.pop()
            player1.hand.append(card)
        if i % 2 == 1:
            card = game.deck.pop()
            player2.hand.append(card)
    return game

#each player picks the first card from the deck
#and the winner takes both cards, the looser is the person with 0 cards
def war_play(game):
    count = 0
    player1 = game.players[0]
    player2 = game.players[1]
    
    complete = False
    while not complete:
        if len(player1.hand) == 0 and len(player2.hand) == 0:
            return game, "draw", count
        elif len(player2.hand) == 0:
            return game, "player 1", count
        elif len(player1.hand) == 0:
            return game, "player 2", count
        
        else:
            count += 1
            
            player1_card = player1.hand.pop()
            player1_card_value = player1_card [0]
            player1_card_value = high_to_low_values[player1_card_value]

            player2_card = player2.hand.pop()
            player2_card_value = player2_card[0]
            player2_card_value = high_to_low_values[player2_card_value]

            if player1_card_value > player2_card_value:
                won = [player1_card, player2_card]
                random.shuffle(won)
                player1.hand[:0] = won
                player1.score += 1

            if player2_card_value > player1_card_value:
                won = [player1_card, player2_card]
                random.shuffle(won)
                player2.hand[:0] = won
                player2.score += 1  


        
#creates the game by using the class then calls each function to deal and actually play the game
#this is then printed in a readable way for the user
def create_war_game():
    war = Create_game(shuffle())
    p1 = input("Enter player 1: ")
    p2 = input("Enter player 2: ")
    war.add_player(p1)
    war.add_player(p2)
    
    war = war_deal(war)
    war, result, count = war_play(war)
    
    print("\n*******GAME RESULTS*******")
    print(f"Players: {war.players_name}\n")
    print(f"Winner: {result}\n")
    print(f"Rounds: {count}\n")
    print("**************************")

create_war_game()

