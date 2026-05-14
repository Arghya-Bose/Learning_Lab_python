import pygame

# Initialize Pygame
pygame.init()

# Set up the window
win_width = 640
win_height = 480
win = pygame.display.set_mode((win_width, win_height))

# Set the window title
pygame.display.set_caption("My Graphics Program")

# Set the background color
bg_color = (0, 0, 255) # blue

# Main game loop
running = True
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the background with the bg_color
    win.fill(bg_color)

    # Update the screen
    pygame.display.flip()

# Clean up
pygame.quit()
