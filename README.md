# BlackJack

A command-line Blackjack game written in Python. Play against the computer, manage your Aces automatically, and try to get as close to 21 as possible without going over.

## Features

- **ASCII Art Logo** loaded from `art.py` at startup
- **Automatic Ace Handling** — converts an Ace from `11` to `1` if your hand exceeds `21`
- **Dealer AI** — the computer automatically draws cards until its total is at least `17`
- **Interactive Hit/Pass Loop** with instant win, loss, and draw results
- **Play Again Option** to start fresh rounds without restarting the script

## Project Structure

```text
BlackJack/
├── BlackJack.py   # Main game logic
├── art.py         # ASCII logo art
├── .gitignore
└── README.md
```

## Prerequisites

- **Python 3.x** (no external packages required — uses only the standard `random` module)

## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/BlackJack.git](https://github.com/YOUR-USERNAME/BlackJack.git)
   cd BlackJack
   ```
2. Run the game:
   ```bash
   python BlackJack.py
   ```

## How to Play

1. You and the computer each start with a card, and you are dealt a second card right away.
2. Type **`y`** to draw another card (hit) or **`n`** to pass (stand).
3. If your score exceeds `21` and you have an Ace (`11`), it automatically turns into a `1`.
4. After you pass, the computer draws cards until its score reaches at least `17`.
5. Whoever is closer to `21` without going over wins!
6. Type **`y`** at the end of a round to play again, or **`n`** to exit.