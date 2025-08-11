# Snake Game

A classic Snake game implemented in Python using Pygame.

## Features

- Classic snake gameplay with arrow key controls
- Score tracking
- Pause functionality (Press 'P')
- Game over screen with restart option
- Smooth graphics with colored snake segments
- Food spawning system

## Installation

1. Make sure you have Python installed on your system
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Or install pygame directly:
   ```bash
   pip install pygame==2.5.0
   ```

## How to Run

1. Navigate to the project directory
2. Run the snake game:
   ```bash
   python snake_game.py
   ```

## Controls

- **Arrow Keys**: Move the snake (Up, Down, Left, Right)
- **P**: Pause/Unpause the game
- **SPACE**: Restart the game (when game over)
- **ESC**: Quit the game

## Game Rules

1. Control the snake using arrow keys
2. Eat the red food to grow and increase your score
3. Avoid hitting the walls or your own body
4. Try to get the highest score possible!

## Game Features

- **Snake**: Green snake with a lighter green head
- **Food**: Red squares that appear randomly
- **Score**: Displayed in the top-left corner
- **Pause**: Press 'P' to pause/unpause the game
- **Game Over**: Shows final score and restart options

## Requirements

- Python 3.6+
- Pygame 2.5.0

## Troubleshooting

If you encounter any issues:

1. Make sure pygame is properly installed:
   ```bash
   pip install pygame
   ```

2. If you get a display error, try running:
   ```bash
   python -c "import pygame; pygame.init()"
   ```

3. On some systems, you might need to install additional dependencies for pygame to work properly.

Enjoy the game! 🐍 