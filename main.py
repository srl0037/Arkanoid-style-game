# main.py file for Arkanoid-style game

import pygame
import sys
import random

# pygame setup
pygame.init()

# screen dimensions
screen = pygame.display.set_mode((1000, 800))
screen_width = int(screen.get_width())
screen_height = int(screen.get_height())

# title of window and game icon
pygame.display.set_caption("Arkanoid")
icon = pygame.image.load("gambling.png")
pygame.display.set_icon(icon)

# creation of clock
clock = pygame.time.Clock()
running = True
dt = 0

# list of all rects currently being drawn
# dict of all rects and then color
all_rects = []
rect_colors = []
bar_rect = []

# ball initialization
ballX = screen_width / 2
ballY = (screen_height - (screen_height / 6))
ball_diam = 10
ballY_change = 0
ballX_change = 0
ball_state = "first_play"


# bar initialization
barX = (screen_width / 2)-(125/2)
barY = ((screen_height - (screen_height / 6))+10)
bar_width = 125
bar_height = 25
barX_change = 0


# first block creation
blockX_OG = int(screen_width - screen_width + 10)
blockY_OG = int(screen_height - (screen_height) + 10)

# dimensions of block
block_width = int(screen_width/ 10)
block_height = int (screen_height / 20)

# screen width/block width * screen_height/4
lim_width = int((screen_width-block_width) / (block_width)) # num by width limit
lim_height = int((screen_height / block_height) / 3)
num_block = int(lim_width * lim_height) 

blocks = []

color_list = ["white", "red", "yellow", "blue", "pink", "green", "gray"]

# creation of all blocks
for i in range (int(lim_height)):
    row = []
    for j in range(int(lim_width)):
        blockX = int((blockX_OG) + ((block_width + 10) * j))
        blockY = int(blockY_OG + (block_height * i) + 10)
        if i <= len(color_list):
            color = color_list[i]
        else:
            color = random.choice(color_list)
        row.append((blockX, blockY, color))
    
    blockY_OG += 10
    # append to the row of blocks
    blocks.append(row)

# make a list of everything as a rect and then a list of its corresponding color
for row in blocks:
    for blockX, blockY, color in row:
        new_rect = pygame.Rect(blockX, blockY, block_width, block_height)
        all_rects.append(new_rect)
        rect_colors.append(color)


# rendering functions

# draw the ball
def draw_ball (x, y):
    ball_pos = pygame.Vector2(x, y)
    pygame.draw.circle(screen, "white", ball_pos, ball_diam)

# draw the bar
def draw_bar (x, y):
    # clear the previous position of the bar stored in a list
    bar_rect.clear()
    bar_pos = pygame.Rect(x, y, bar_width, bar_height)
    # append new position to a list
    bar_rect.append(bar_pos)
    pygame.draw.rect(screen, "white", bar_pos, width=10, border_radius=25) 

def draw_block ():
    # for every rectangle, render with its corresponding color
    for rect in all_rects:
        for colors in rect_colors:
            if rect_colors.index(colors) == all_rects.index(rect):
                color_drawn = colors
        pygame.draw.rect(screen, color_drawn, rect)

def bar_collision_change(ballX, ballY, bar, ballX_change):
    # bar center, top L, top R
    bar_leftX = bar.topleft[0] # this is just the x of the (x, y) pair
    bar_rightX = bar.topright[0]
    bar_center = (bar_leftX + ((bar_rightX - bar_leftX)/2))  # x value of bar center
    # how far the bar hit from the center of the bar
    collision_distance = ballX - bar_center # this is the x value
    if collision_distance == 0:
        barX_change = 0.1
    else:
        # this changes the angle the bar bounces off of the bar
        barX_change = (collision_distance)*(0.1)
    return barX_change

# game loop
while running:
    # rgb screen fill
    screen.fill((0,0,0))

    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # key board interaction
            # if space, ball launch
            # if arrows, the bar moves
        if event.type == pygame.KEYDOWN:
            # space bar launches ball at first play
            if event.key == pygame.K_SPACE:
                if ball_state == "first_play":
                    ballX_change = 0.5
                    ballY_change = -5
                    ball_state = "ready"
            # left and right keys move bar (also a/d keys move bar)
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                barX_change = -10
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                barX_change = 10
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_a or event.key == pygame.K_d:
                barX_change = 0

        # return which rect was clicked
        # for debugging purposes, not removed
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            for rect in all_rects:
                if rect.collidepoint(mouse_pos):
                    print (f"clicked on rect at pos: {rect.topleft}")


    # bar movement
    barX += barX_change

    # bar boundary conditions for edges of screen
    if barX <=0:
        barX = 0
    elif barX >= (screen_width - bar_width):
        barX = (screen_width - bar_width)

    # "first play" conditions
    if ball_state == "first_play":
        ballX = (barX + (bar_width)/2)
        ballY = (screen_height - (screen_height / 6)) 


    # ball movement
    ballY += ballY_change
    ballX += ballX_change
    
    # horizontal surface: if ball hits rectangle the y_velocity changes signs
    for rect in all_rects:
        if rect.collidepoint(ballX+5, ballY) or rect.collidepoint(ballX-5, ballY) or rect.collidepoint(ballX, ballY):
            ballY_change = (-1) * ballY_change
            ballY += ballY_change
            ballX += ballX_change
            rect_index = all_rects.index(rect)
            all_rects.remove(rect)
            rect_colors.pop(rect_index)
    
    # horizontal surface: if ball hits ceiling 
    if ballY < 0:
        ballY_change = (-1) * ballY_change
        ballY += ballY_change
        ballX += ballX_change

    # horizontal surface: if ball hirts the bar   
    for bar in bar_rect:
        if bar.collidepoint(ballX, ballY):
            ballX_change = bar_collision_change(ballX, ballY, bar, ballX_change)
            ballY_change = (-1) * ballY_change
            ballY += ballY_change
            ballX += ballX_change
    

    # vertical surface: if ball hits the walls
    if ballX <= 0:
        ballX_change = (-1) * ballX_change
        ballY += ballY_change
        ballX += ballX_change
    elif ballX >= (screen_width - ball_diam):
        ballX_change = (-1) * ballX_change
        ballY += ballY_change
        ballX += ballX_change

    # bottom of screen: if the ball misses the bar
    if ballY >= screen_height:
        ball_state = "first_play"

    # render the game
    draw_ball(ballX, ballY)
    draw_bar (barX, barY)
    draw_block()

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()