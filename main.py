import pygame
import sys

# Initialize Pygame
pygame.init()

# --- Game Constants ---
# Window Dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Simple Pygame Pong")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# --- Game Objects ---
# Ball
ball = pygame.Rect(screen_width // 2 - 15, screen_height // 2 - 15, 30, 30)
ball_speed_x = 7
ball_speed_y = 7

# Player Paddle (Left)
player_paddle = pygame.Rect(50, screen_height // 2 - 60, 10, 120)
player_speed = 8

# Computer Paddle (Right)
computer_paddle = pygame.Rect(screen_width - 60, screen_height // 2 - 60, 10, 120)
computer_speed = 7  # This will be the AI's speed

# --- AI Function (Simple Logic) ---
def computer_ai():
    # If the ball is above the computer paddle's center, move paddle up
    if computer_paddle.top < ball.y:
        computer_paddle.y += computer_speed
    # If the ball is below the computer paddle's center, move paddle down
    if computer_paddle.bottom > ball.y:
        computer_paddle.y -= computer_speed

    # Keep computer paddle on screen
    if computer_paddle.top < 0:
        computer_paddle.top = 0
    if computer_paddle.bottom > screen_height:
        computer_paddle.bottom = screen_height

# --- Game Loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Player Movement (Manual Control)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player_paddle.top > 0:
        player_paddle.y -= player_speed
    if keys[pygame.K_s] and player_paddle.bottom < screen_height:
        player_paddle.y += player_speed
        
    # 2. Ball Movement
    ball.x += ball_speed_x
    ball.y += ball_speed_y
    
    # 3. Ball Collision (Top/Bottom)
    if ball.top <= 0 or ball.bottom >= screen_height:
        ball_speed_y *= -1
    
    # 4. Paddle Collision
    if ball.colliderect(player_paddle) or ball.colliderect(computer_paddle):
        ball_speed_x *= -1

    # 5. Goal Check (Ball goes off screen left/right)
    if ball.left <= 0 or ball.right >= screen_width:
        # Reset the ball to the center (You can add scoring here)
        ball.center = (screen_width // 2, screen_height // 2)
        ball_speed_x *= -1 # Start in the opposite direction
        
    # 6. --- AI Implementation ---
    computer_ai()

    # 7. Drawing Everything
    screen.fill(black)
    pygame.draw.rect(screen, white, player_paddle)
    pygame.draw.rect(screen, white, computer_paddle)
    pygame.draw.ellipse(screen, red, ball)
    
    # Draw a line in the middle
    pygame.draw.aaline(screen, white, (screen_width // 2, 0), (screen_width // 2, screen_height))
    
    # Update the window
    pygame.display.flip()
    
    # Control the frame rate
    pygame.time.Clock().tick(60)

pygame.quit()
sys.exit()