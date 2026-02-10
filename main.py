'''
import pygame,sys

pygame.init()
SCREEN = pygame.display.set_mode((1000,500))

 
white = (255,255,255)
black = (0,0,0)
d_blue = (21, 27, 61)
red = (255,0,0)
blue = (0,0,255)
green = (0,255,0)

SCREEN.fill(d_blue)
while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            position = pygame.mouse.get_pos()
            print("X : {} and Y : {}".format(position[0],position[1]))

    pygame.draw.circle(SCREEN,green,(60,60),50)
    pygame.display.update()
'''
'''
import pygame,sys, numpy as np,matplotlib.pyplot as plt

pygame.init()
SCREEN = pygame.display.set_mode((600,400))

scrn = np.array([
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,1,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,1,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1],
    [1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,1,1,0,0,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,1,1,1,0,0,1,0,0,1],
    [1,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
])


while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            position = pygame.mouse.get_pos()
            print("X : {}, Y : {}".format(position[0],position[1]))
    
    pygame.draw.circle(SCREEN,(255,255,0),(450,450),10)


    def boundary(x,y):
        if scrn[y,x]==0:
            scrn[y,x]=1
            boundary(x+1,y)
            boundary(x-1,y)
            boundary(x,y+1)
            boundary(x,y-1)
    boundary(0,0)
    plt.imshow(scrn)
    plt.show()
    pygame.display.update()
pygame.quit()
'''


#pyame and sys libraries
import pygame
import sys
import random
import time

# Initialize pygame
pygame.init()
pygame.font.init()

# Set the frames
clk = pygame.time.Clock()

# Declare required colors
YELLOW = (255, 235, 0)
PURPLE = (80, 0, 90)
RED = (225, 0, 0)
LIGHT_PURPLE = (168, 101, 201)


# Create the maze of pac-man
maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,1,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,1,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,0,0,0,1,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,1,1,0,1,0,1,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,1,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,0,0,1,1,0,1,1,1,0,1],
    [1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,1,0,1,0,1,0,0,1,0,1,0,0,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,1,1,1,0,1,0,1,1,1,1,0,0,1,0,0,1],
    [1,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],

]

# Define maze characteristics
BLOCK, PADDING = 20, 40
rows = len(maze)
cols = len(maze[0])
SCREEN_WIDTH = cols * BLOCK + PADDING * 2
SCREEN_HEIGHT = rows * BLOCK + PADDING * 2
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pac-Man Text Maze")

# Define Pac-man and enemy features
PAC_X, PAC_Y = 470, 130
PAC_SPEED = 0.5

SCORE = 0
COIN_COUNT = 0
COIN_COUNT = sum(row.count(2) for row in maze)


STAGE_1_ENEMY_X,STAGE_1_ENEMY_Y = 110,150
STAGE_2_ENEMY_X,STAGE_2_ENEMY_Y = 750,110
ENEMY_MODE = "RANDOM"
toggle_pressed = False
enemy_speed = 1

DIRECTION = [
    (1,0),
    (-1,0),
    (0,1),
    (0,-1)
]

def choose_direction():
    return random.choice(DIRECTION)

enemies = [
    {"x": 110, "y": 150, "dir": choose_direction()},
    {"x": 550, "y": 150, "dir": choose_direction()},
    {"x": 110, "y": 150, "dir": choose_direction()},
    {"x": 110, "y": 110, "dir": choose_direction()},
    {"x": 550, "y": 150, "dir": choose_direction()},
    {"x": 550, "y": 110, "dir": choose_direction()},
    {"x": 670, "y": 150, "dir": choose_direction()},
    {"x": 670, "y": 110, "dir": choose_direction()},
  
]
enemy_direction = random.choice(DIRECTION)
ENEMY_SPEED = 1

# Add coins once
for r in range(rows):
    for c in range(cols):
        if maze[r][c] == 0:
            maze[r][c] = 2


# Check if the pac-man can move or not
def can_move(px, py):
    col = int((px - PADDING) // BLOCK)
    row = int((py - PADDING) // BLOCK)
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False
    return maze[row][col] != 1

# get the coins
def get_coins(px, py):
    col = int((px - PADDING) // BLOCK)
    row = int((py - PADDING) // BLOCK)
    if maze[row][col] == 2:
        maze[row][col] = 0
        return 1
    return 0

# Convert pixel to grid
def pixel_to_grid(px,py):
    cols = (px - PADDING)//BLOCK
    rows = (py - PADDING)//BLOCK
    return rows,cols

# Function to check enemy collision with pac - man
def enemy_collision(px,py,ex,ey):
    pac_row,pac_col = pixel_to_grid(px,py)
    enemy_row,enemy_col =  pixel_to_grid(ex,ey)
    return (pac_row == enemy_row) and (enemy_col == pac_col)

# Check valid direction for the pac-man
def valid_direction(row,col):
    moves = []
    for dx,dy in DIRECTION:
        r = row + dy
        c = col + dx
        if 0 <= r <= rows and 0 <= c <= cols and maze[r][c] != 1:
            moves.append((dx,dy))
    return moves

def chase_direction(er, ec, pr, pc):
    best = None
    best_dist = 10**9
    for dx, dy in valid_direction(er, ec):
        r = er + dy
        c = ec + dx
        d = abs(r - pr) + abs(c - pc)
        if d < best_dist:
            best_dist = d
            best = (dx, dy)
    return best

def is_intersection(row, col):
    return len(valid_direction(row, col)) > 2

while True: 
    # Extra functionalities for the pygame window
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            print("X = {}, Y = {}".format(pos[0],pos[1]))
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_m and pygame.key.get_mods() & pygame.KMOD_SHIFT:
                if not toggle_pressed:
                    ENEMY_MODE = "CHASE" if ENEMY_MODE == "RANDOM" else "RANDOM"
                    print("Enemy Mode:", ENEMY_MODE)
                    toggle_pressed = True

        if e.type == pygame.KEYUP:
            if e.key == pygame.K_m:
                toggle_pressed = False

    # give color to the screen
    SCREEN.fill(PURPLE)

    # Draw walls and coins
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 1:
                pygame.draw.rect(
                    SCREEN, YELLOW,
                    (c * BLOCK + PADDING, r * BLOCK + PADDING, BLOCK, BLOCK)
                )
            elif maze[r][c] == 2:
                if (c * BLOCK + PADDING + 10, r * BLOCK + PADDING + 10) not in [(110,150),(110,110),(550,150),(550,110),(670,150),(670,110),(750,230)]:
                    pygame.draw.circle(
                        SCREEN, YELLOW,
                        (c * BLOCK + PADDING + 10, r * BLOCK + PADDING + 10), 2
                    )
                    

    # Move the pac-man
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and can_move(PAC_X + PAC_SPEED, PAC_Y):
        PAC_X += PAC_SPEED
    if keys[pygame.K_LEFT] and can_move(PAC_X - PAC_SPEED, PAC_Y):
        PAC_X -= PAC_SPEED
    if keys[pygame.K_UP] and can_move(PAC_X, PAC_Y - PAC_SPEED):
        PAC_Y -= PAC_SPEED
    if keys[pygame.K_DOWN] and can_move(PAC_X, PAC_Y + PAC_SPEED):
        PAC_Y += PAC_SPEED

    pygame.draw.circle(SCREEN, LIGHT_PURPLE, (int(PAC_X), int(PAC_Y)), 8)

    #pygame.draw.circle(SCREEN,RED,(STAGE_1_ENEMY_X,STAGE_1_ENEMY_Y),7)
   


    # Pac-man getting coins
    SCORE += get_coins(PAC_X, PAC_Y)
    if SCORE == COIN_COUNT:
        text = pygame.font.SysFont('Arial',32).render('HURRAY!!! YOU COLLECTED ALL THE COINS!!!')
        SCREEN.blit(text, (SCREEN_WIDTH - 220, 10))

    text = pygame.font.SysFont('Arial', 32).render(
        'SCORE : ' + str(SCORE), True, YELLOW
    )
    SCREEN.blit(text, (SCREEN_WIDTH - 220, 10))

    mode_text = pygame.font.SysFont('Arial', 20).render(
        f"MODE: {ENEMY_MODE}", True, YELLOW
    ) 
    SCREEN.blit(mode_text, (20, 10))

    #if enemy_collision(PAC_X,PAC_Y,STAGE_1_ENEMY_X,STAGE_1_ENEMY_Y):
        #pygame.quit(); sys.exit()
      


    for enemy in enemies:
        dx, dy = enemy["dir"]
        if not can_move(enemy["x"] + dx, enemy["y"] + dy):
            enemy["dir"] = random.choice(DIRECTION)
        enemy["x"] += enemy["dir"][0] * ENEMY_SPEED
        enemy["y"] += enemy["dir"][1] * ENEMY_SPEED

        pygame.draw.circle(SCREEN, RED, (int(enemy["x"]), int(enemy["y"])), 7)

     
        if enemy_collision(PAC_X, PAC_Y, enemy["x"], enemy["y"]):
            pygame.quit()
            sys.exit()

        enemy_row, enemy_col = pixel_to_grid(enemy["x"], enemy["y"])
        pac_row, pac_col = pixel_to_grid(PAC_X, PAC_Y)

        moves = valid_direction(enemy_row, enemy_col)
        if moves:   
            if ENEMY_MODE == "RANDOM":
                enemy_direction = choose_direction()
            else:  # CHASE
                enemy_direction = chase_direction(enemy_row, enemy_col, pac_row, pac_col)
            enemy["x"] += enemy_direction[0] * enemy_speed
            enemy["y"] += enemy_direction[1] * enemy_speed
    
        if enemy_collision(PAC_X, PAC_Y, enemy["x"], enemy["y"]):
            pygame.quit()
            sys.exit()
    

    # set the frames
    clk.tick(60)
    pygame.display.update()
'''
#pyame and sys libraries 
import pygame
import sys
import random
import time

pygame.init()
pygame.font.init()

clk = pygame.time.Clock()

YELLOW = (255, 235, 0)
PURPLE = (80, 0, 90)
RED = (225, 0, 0)
LIGHT_PURPLE = (168, 101, 201)

maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,1,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,1,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,0,0,1,0,1,1,1,0,1],
    [1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,1,0,1,0,1,0,0,1,1,0,0,0,1,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,1,1,1,0,1,0,1,1,1,0,0,1,0,0,1],
    [1,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

BLOCK, PADDING = 20, 40
rows = len(maze)
cols = len(maze[0])

SCREEN_WIDTH = cols * BLOCK + PADDING * 2
SCREEN_HEIGHT = rows * BLOCK + PADDING * 2
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pac-Man Text Maze")

PAC_X, PAC_Y = 470, 130
PAC_SPEED = 0.5

DIRECTION = [(1,0), (-1,0), (0,1), (0,-1)]

enemies = [
    {"x":110, "y":150, "dir":random.choice(DIRECTION)},
    {"x":550, "y":150, "dir":random.choice(DIRECTION)},
    {"x":110, "y":110, "dir":random.choice(DIRECTION)},
]

ENEMY_SPEED = 1

def can_move(px, py):
    col = int((px - PADDING)//BLOCK)
    row = int((py - PADDING)//BLOCK)
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False
    return maze[row][col] != 1

def pixel_to_grid(px,py):
    return int((py - PADDING)//BLOCK), int((px - PADDING)//BLOCK)

def enemy_collision(px,py,ex,ey):
    pr, pc = pixel_to_grid(px,py)
    er, ec = pixel_to_grid(ex,ey)
    return pr == er and pc == ec

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Draw walls and coins
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 1:
                pygame.draw.rect(
                    SCREEN, YELLOW,
                    (c * BLOCK + PADDING, r * BLOCK + PADDING, BLOCK, BLOCK)
                )
            elif maze[r][c] == 2:
                if (c * BLOCK + PADDING + 10, r * BLOCK + PADDING + 10) not in [(110,150),(110,110),(550,150),(550,110),(670,150),(670,110),(750,230)]:
                    pygame.draw.circle(
                        SCREEN, YELLOW,
                        (c * BLOCK + PADDING + 10, r * BLOCK + PADDING + 10), 2
                    )
    SCREEN.fill(PURPLE)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and can_move(PAC_X + PAC_SPEED, PAC_Y): PAC_X += PAC_SPEED
    if keys[pygame.K_LEFT] and can_move(PAC_X - PAC_SPEED, PAC_Y): PAC_X -= PAC_SPEED
    if keys[pygame.K_UP] and can_move(PAC_X, PAC_Y - PAC_SPEED): PAC_Y -= PAC_SPEED
    if keys[pygame.K_DOWN] and can_move(PAC_X, PAC_Y + PAC_SPEED): PAC_Y += PAC_SPEED

    pygame.draw.circle(SCREEN, LIGHT_PURPLE, (int(PAC_X), int(PAC_Y)), 8)

    for enemy in enemies:
        dx, dy = enemy["dir"]
        if not can_move(enemy["x"] + dx, enemy["y"] + dy):
            enemy["dir"] = random.choice(DIRECTION)
        enemy["x"] += enemy["dir"][0] * ENEMY_SPEED
        enemy["y"] += enemy["dir"][1] * ENEMY_SPEED

        pygame.draw.circle(SCREEN, RED, (int(enemy["x"]), int(enemy["y"])), 7)

        # 🔥 ENEMY COLLISION EVENT (ADDED)
        if enemy_collision(PAC_X, PAC_Y, enemy["x"], enemy["y"]):
            pygame.quit()
            sys.exit()

    clk.tick(60)
    pygame.display.update()
'''
