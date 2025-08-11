import pygame
import random
import sys
from pygame.locals import *

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
SNAKE_SPEED = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)  # Cartoon character body
LIGHT_BLUE = (100, 150, 255)  # Cartoon character head
RED = (255, 0, 0)
GREEN = (0, 255, 0)  # Leaf color
ORANGE = (255, 165, 0)  # Food color
DARK_BLUE = (0, 50, 150)  # Cartoon character body segments
YELLOW = (255, 255, 0)  # Eyes
PINK = (255, 192, 203)  # Cheeks

class CartoonGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Cartoon Character Game')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset_game()
    
    def reset_game(self):
        """Reset the game to initial state"""
        self.cartoon = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = [1, 0]  # Start moving right
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.paused = False
    
    def generate_food(self):
        """Generate food at random position"""
        while True:
            food_pos = (random.randint(0, GRID_WIDTH - 1), 
                       random.randint(0, GRID_HEIGHT - 1))
            if food_pos not in self.cartoon:
                return food_pos
    
    def handle_events(self):
        """Handle keyboard and mouse events"""
        for event in pygame.event.get():
            if event.type == QUIT:
                return False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    return False
                elif event.key == K_SPACE and self.game_over:
                    self.reset_game()
                elif event.key == K_p and not self.game_over:
                    self.paused = not self.paused
                elif not self.paused and not self.game_over:
                    self.handle_movement(event.key)
        return True
    
    def handle_movement(self, key):
        """Handle cartoon movement based on key presses"""
        if key == K_UP and self.direction != [0, 1]:
            self.direction = [0, -1]
        elif key == K_DOWN and self.direction != [0, -1]:
            self.direction = [0, 1]
        elif key == K_LEFT and self.direction != [1, 0]:
            self.direction = [-1, 0]
        elif key == K_RIGHT and self.direction != [-1, 0]:
            self.direction = [1, 0]
    
    def update(self):
        """Update game state"""
        if self.paused or self.game_over:
            return
        
        # Move cartoon character
        new_head = (self.cartoon[0][0] + self.direction[0],
                   self.cartoon[0][1] + self.direction[1])
        
        # Check for collisions
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
            new_head[1] < 0 or new_head[1] >= GRID_HEIGHT or
            new_head in self.cartoon):
            self.game_over = True
            return
        
        self.cartoon.insert(0, new_head)
        
        # Check if food is eaten
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
        else:
            self.cartoon.pop()
    
    def draw_cartoon_segment(self, x, y, is_head=False):
        """Draw a cartoon character segment"""
        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        
        if is_head:
            # Draw head with face features
            pygame.draw.rect(self.screen, LIGHT_BLUE, rect)
            pygame.draw.rect(self.screen, WHITE, rect, 2)  # Border
            
            # Draw eyes
            eye_size = 3
            eye_y = y * GRID_SIZE + GRID_SIZE // 3
            left_eye_x = x * GRID_SIZE + GRID_SIZE // 4
            right_eye_x = x * GRID_SIZE + 3 * GRID_SIZE // 4
            
            pygame.draw.circle(self.screen, YELLOW, (left_eye_x, eye_y), eye_size)
            pygame.draw.circle(self.screen, YELLOW, (right_eye_x, eye_y), eye_size)
            
            # Draw cheeks
            cheek_size = 2
            cheek_y = y * GRID_SIZE + 2 * GRID_SIZE // 3
            left_cheek_x = x * GRID_SIZE + GRID_SIZE // 6
            right_cheek_x = x * GRID_SIZE + 5 * GRID_SIZE // 6
            
            pygame.draw.circle(self.screen, PINK, (left_cheek_x, cheek_y), cheek_size)
            pygame.draw.circle(self.screen, PINK, (right_cheek_x, cheek_y), cheek_size)
            
        else:
            # Draw body segments
            pygame.draw.rect(self.screen, BLUE, rect)
            pygame.draw.rect(self.screen, WHITE, rect, 1)  # Border
            
            # Add some character to body segments
            center_x = x * GRID_SIZE + GRID_SIZE // 2
            center_y = y * GRID_SIZE + GRID_SIZE // 2
            pygame.draw.circle(self.screen, DARK_BLUE, (center_x, center_y), 2)
    
    def draw(self):
        """Draw the game"""
        self.screen.fill(BLACK)
        
        # Draw cartoon character
        for i, segment in enumerate(self.cartoon):
            is_head = (i == 0)
            self.draw_cartoon_segment(segment[0], segment[1], is_head)
        
        # Draw food (make it look like a cartoon apple)
        food_rect = pygame.Rect(self.food[0] * GRID_SIZE, self.food[1] * GRID_SIZE,
                               GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(self.screen, ORANGE, food_rect)
        pygame.draw.rect(self.screen, WHITE, food_rect, 1)  # Border
        
        # Add a small green leaf to the apple
        leaf_x = self.food[0] * GRID_SIZE + GRID_SIZE // 2
        leaf_y = self.food[1] * GRID_SIZE + 2
        pygame.draw.circle(self.screen, GREEN, (leaf_x, leaf_y), 2)
        
        # Draw score
        score_text = self.font.render(f'Score: {self.score}', True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # Draw game over screen
        if self.game_over:
            self.draw_game_over()
        elif self.paused:
            self.draw_pause_screen()
        
        pygame.display.flip()
    
    def draw_game_over(self):
        """Draw game over screen"""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render('GAME OVER!', True, RED)
        score_text = self.font.render(f'Final Score: {self.score}', True, WHITE)
        restart_text = self.font.render('Press SPACE to restart', True, WHITE)
        quit_text = self.font.render('Press ESC to quit', True, WHITE)
        
        self.screen.blit(game_over_text, 
                        (WINDOW_WIDTH // 2 - game_over_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 - 60))
        self.screen.blit(score_text, 
                        (WINDOW_WIDTH // 2 - score_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(restart_text, 
                        (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(quit_text, 
                        (WINDOW_WIDTH // 2 - quit_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 + 60))
    
    def draw_pause_screen(self):
        """Draw pause screen"""
        pause_text = self.font.render('PAUSED', True, WHITE)
        resume_text = self.font.render('Press P to resume', True, WHITE)
        
        self.screen.blit(pause_text, 
                        (WINDOW_WIDTH // 2 - pause_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(resume_text, 
                        (WINDOW_WIDTH // 2 - resume_text.get_width() // 2, 
                         WINDOW_HEIGHT // 2 + 20))
    
    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(SNAKE_SPEED)
        
        pygame.quit()
        sys.exit()

def main():
    """Main function to start the game"""
    print("Starting Cartoon Character Game...")
    print("Controls:")
    print("- Arrow keys to move")
    print("- P to pause/unpause")
    print("- SPACE to restart after game over")
    print("- ESC to quit")
    print("\nEnjoy the game!")
    
    game = CartoonGame()
    game.run()

if __name__ == "__main__":
    main() 