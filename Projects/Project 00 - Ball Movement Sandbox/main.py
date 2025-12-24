'''
Project 00 - Ball Movement Sandbox (2D)
Goal: Learn the "game loop" (input -> update -> draw) and state (position, speed).
Library used: pygame

MENTAL GOAL (this matters more than the code):
    - Understand what a "game loop" is
    - Understand what "state" is
    - Understand how input changes state over time

A game is NOT:
    - a bunch of random commands

A game IS:
    - a loop that runs forever
    - each loop:
        1) reads input
        2) updates state
        3) draws the new state
'''

import pygame # Importing the library gives a window, timing, and drawing

#------------------------------
# Step 1: Basic configuration
#------------------------------

# Window size (in pixels)
WIDTH, HEIGHT = 800, 600

# Frames per second (how often we update the game)
FPS = 60

# Ball settings
BALL_RADIUS = 20
BALL_SPEED = 300 # pixels per second (we'll use delta time so it's smooth)


#------------------------------
# Step 2: Initialize pygame
#------------------------------

pygame.init() # turns on pygame modules
screen = pygame.display.set_mode((WIDTH, HEIGHT)) # creates the window and the main render target
clock = pygame.time.Clock() # helps us control FPS (and measure delta time)


#------------------------------
# Step 3: Game state (variables that change)
#------------------------------

# Position is "state": it changes over time.
# We'll store the ball center as floats so movement is smooth

ball_x = WIDTH / 2
ball_y = HEIGHT / 2


#------------------------------
# Step 4: Main game loop
#------------------------------

running = True
while running:
    # dt = "delta time": seconds since last frame.
    # Using dt makes movement consistent even if FPS varies
    dt = clock.tick(FPS) / 1000.0

    #------------------------------
    # 4A) Handle events (quit, etc.)
    #------------------------------
    for event in pygame.event.get():
        # If user clicks the X button, we should exit.
        if event.type == pygame.QUIT:
            running = False

    #------------------------------
    # 4B) Handle input (WASD)
    #------------------------------

    # Reads continuous key state (held down), not single events
    keys = pygame.key.get_pressed()

    # We build a movement direction from keys.
    # Start with zero (not moving).
    move_x = 0
    move_y = 0

    # Horizontal movement
    if keys[pygame.K_a]:
        move_x -= 1
    if keys[pygame.K_d]:
        move_x += 1

    # Vertical movement
    if keys[pygame.K_w]:
        move_y -= 1
    if keys[pygame.K_s]:
        move_y += 1

    #------------------------------
    # 4C) Update game state (move the ball)
    #------------------------------

    # Convert direction into actual pixels moved this frame.
    # We multiply by speed (pixels/sec) and dt (sec)
    ball_x += move_x * BALL_SPEED * dt
    ball_y += move_y * BALL_SPEED * dt

    # Keep the ball on screen (simple boundary clamp)
    if ball_x < BALL_RADIUS:
        ball_x = BALL_RADIUS
    if ball_x > WIDTH - BALL_RADIUS:
        ball_x = WIDTH - BALL_RADIUS
    if ball_y < BALL_RADIUS:
        ball_y = BALL_RADIUS
    if ball_y > HEIGHT - BALL_RADIUS:
        ball_y = HEIGHT - BALL_RADIUS

    #------------------------------
    # 4D) Draw everything
    #------------------------------

    # Fill background (RGB)
    screen.fill((20, 20, 25))

    # Draw the ball (color, position, radius)
    pygame.draw.circle(screen, (240, 240, 255), (int(ball_x), int(ball_y)), BALL_RADIUS)

    # Update the window with what we drew
    pygame.display.flip()


#------------------------------
# Step 5: Clean exit
#------------------------------
pygame.quit()