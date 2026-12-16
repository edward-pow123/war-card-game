# War Card Game
A terminal simulation of the card game War, written in Python. Enter two player names and the program shuffles, deals and plays the whole game, then shows the result. From the classes and functions this creates a framework for creating other card games.
## Features
- Standard 52-card deck with four suits.
- Random shuffle before dealing.
- Each player is dealt 26 cards.
- The game plays itself automatically.
- Shows the winner and the number of rounds.
## Requirements
- Python 3.6 or later
- No external libraries
## How to run
```bash
python main.py
```
Enter a name for each player when asked. The results appear once the game has finished.
## Rules
### Standard War Rules
1. Each player plays one card per round.
2. The higher card wins, and the winner puts both cards at the bottom of their hand.
3. Aces are high.
4. If the cards are equal, both are removed from the game.
5. The game ends when a player runs out of cards. If both run out together, it is a draw.
## What I learned \ developed
- Creating anonymous objects.
- Learned different functions in the random module.
- Improved my list manipulation.
- Improved my use of object orientated programming.
## Future improvements
- Show the winner's name instead of "player 1" or "player 2".
- Show each round as it is played.
- Add the traditional "war" tie-breaker when cards are equal.
- Add other card games to this framework.
