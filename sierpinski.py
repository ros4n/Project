import pygame
import time

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sierpinski Triangle Fractal - Step by Step")

WHITE = (255, 255, 255)
BACKGROUND_COLOR = (0, 0, 0)

# Function to draw the Sierpinski Triangle step by step
def sierpinski(x, y, size, depth, step):
    if depth == 0:
        return
    else:
        # Draw the triangle
        pygame.draw.polygon(screen, WHITE, [(x, y), 
                                           (x + size, y), 
                                           (x + size / 2, y - size)], 1)
        pygame.display.update()  # Update after drawing the triangle
        time.sleep(0.05)  # Add a delay to make it visible step by step
        
        # Recursively draw 3 smaller triangles
        sierpinski(x, y, size / 2, depth - 1, step)
        sierpinski(x + size / 2, y, size / 2, depth - 1, step)
        sierpinski(x + size / 4, y - size / 2, size / 2, depth - 1, step)

# Function to run the fractal
def run_fractal():
    screen.fill(BACKGROUND_COLOR)  # Clear screen
    x = WIDTH // 4
    y = HEIGHT // 1.5
    size = WIDTH // 2
    depth = 6  # Set the recursion depth (higher = more complex)
    
    # Draw the fractal step by step
    for step in range(depth, 0, -1):
        sierpinski(x, y, size, depth, step)

    # Wait for user to close after the fractal drawing
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        pygame.display.update()

    pygame.quit()
