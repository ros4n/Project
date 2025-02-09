import pygame
import sys
import tree
# Initialize Pygame
pygame.init()

# Screen setup
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Fractals Menu")
depth = 0
# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)

# Fonts
title_font = pygame.font.Font(None, 74)
button_font = pygame.font.Font(None, 50)

# Button class
class Button:
    def __init__(self, x, y, width, height, text, text_color=BLACK, button_color=GRAY, hover_color=DARK_GRAY):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.text_color = text_color
        self.button_color = button_color
        self.hover_color = hover_color
        self.is_hovered = False

    def draw(self, surface):
        current_color = self.hover_color if self.is_hovered else self.button_color
        pygame.draw.rect(surface, current_color, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2)
        text_surface = button_font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)

# Main menu function
def main_menu():
    # Create buttons
    button_one = Button(300, 250, 200, 75, "Tree")
    button_two = Button(300, 350, 200, 75, "Snowflake")
    button_three = Button(250, 450, 350, 75, "Sierpinski Triangle")

    while True:
        screen.fill(WHITE)

        # Draw title
        title = title_font.render("Fractals", True, BLACK)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title, title_rect)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Button hover effects
            button_one.handle_event(event)
            button_two.handle_event(event)
            button_three.handle_event(event)

            # Button click handling
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button_one.rect.collidepoint(event.pos):
                    tree.draw_fractal_tree()  # Call the tree drawing function
                elif button_two.rect.collidepoint(event.pos):
                    import snowflake  # Import snowflake logic dynamically
                    snowflake.run_snowflake(depth)
                elif button_three.rect.collidepoint(event.pos):
                    import sierpinski
                    sierpinski.run_fractal()

        # Draw buttons
        button_one.draw(screen)
        button_two.draw(screen)
        button_three.draw(screen)

        pygame.display.flip()

if __name__ == "__main__":
    main_menu()