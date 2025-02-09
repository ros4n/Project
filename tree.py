import pygame
import math
import sys
import random

WIDTH, HEIGHT = 800, 600

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animated Fractal Tree with Snow")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)

# Coordinate Transformation
def to_screen(pos):
    x, y = pos
    screen_x = WIDTH // 2 + x
    screen_y = HEIGHT // 2 - y
    return (int(screen_x), int(screen_y))

# Recursive Tree Drawing
def tree_commands(length, pos, angle, branch_color):
    if length < 10:
        return
    rad = math.radians(angle)
    new_x = pos[0] + length * math.cos(rad)
    new_y = pos[1] + length * math.sin(rad)
    new_pos = (new_x, new_y)
    
    yield ("line", pos, new_pos, branch_color, 2)
    yield ("circle", new_pos, 2, ORANGE)
    
    new_length = length * 0.75
    yield from tree_commands(new_length, new_pos, angle + 30, BROWN)
    yield from tree_commands(new_length, new_pos, angle - 30, BROWN)

# Snowflake Class
class Snowflake:
    def __init__(self):
        self.x = random.randint(-WIDTH // 2, WIDTH // 2)
        self.y = random.randint(-HEIGHT // 2, HEIGHT // 2)
        self.size = random.randint(2, 5)
        self.speed = random.uniform(1, 3)

    def fall(self):
        self.y -= self.speed
        if self.y < -HEIGHT // 2:
            self.y = HEIGHT // 2
            self.x = random.randint(-WIDTH // 2, WIDTH // 2)

    def draw(self):
        pygame.draw.circle(screen, WHITE, to_screen((self.x, self.y)), self.size)

# Function to Draw the Fractal Tree
def draw_fractal_tree():
    snowflakes = [Snowflake() for _ in range(100)]
    start_pos = (0, -100)
    start_angle = 90
    branch_length = 100
    cmd_gen = tree_commands(branch_length, start_pos, start_angle, GREEN)
    commands = []
    
    running = True
    while running:
        clock.tick(60)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
        
        try:
            for _ in range(3):
                cmd = next(cmd_gen)
                commands.append(cmd)
        except StopIteration:
            pass
        
        screen.fill(BLACK)
        
        for cmd in commands:
            if cmd[0] == "line":
                _, start, end, color, width = cmd
                pygame.draw.line(screen, color, to_screen(start), to_screen(end), width)
            elif cmd[0] == "circle":
                _, center, radius, color = cmd
                pygame.draw.circle(screen, color, to_screen(center), radius)
        
        pygame.display.flip()

    pygame.quit()
    sys.exit()

# Ensure the script runs only when executed directly
if __name__ == "__main__":
    draw_fractal_tree()
