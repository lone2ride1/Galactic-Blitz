'''
# Background sound
mixer.music.load('./assets/background.wav')
mixer.music.play(-1)
'''
import pygame
import random
from pygame import mixer
from button import Button

# Initialise the pygame
pygame.init()
clock = pygame.time.Clock()

# Create the screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Enemy Bomber")
icon = pygame.image.load("./assets/ufo.png")
pygame.display.set_icon(icon)

# Background Image
background = pygame.image.load('./assets/background.png')

# Fonts 
font = pygame.font.Font('freesansbold.ttf', 32)
title_font = pygame.font.Font('freesansbold.ttf', 64)

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREY = (100, 100, 100)
LIGHT_GREY = (160, 160, 160)
BLACK = (0, 0, 0)

# Game state
game_state = "menu"


# Player setup

# Player
playerImg = pygame.image.load('./assets/player.png')
player_pos = pygame.Vector2(370, 480)

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

# Bullet
'''
Bullet state
ready - You can't see the bullet on the screen
fire - bullet is moving on the screen
'''
bulletImg = pygame.image.load('./assets/bullet.png')
bulletX = 0
bulletY = 480
bulletY_change = 10
bullet_state = "ready"

bullets = []
bullet_speed = 10

# Score
score_value = 0




# --------------------GAME FUNCTIONS--------------------
def reset_game():
    global player_pos, playerImg
    global enemyImg, enemyX, enemyY, enemyX_change, enemyY_change, num_of_enemies
    global bulletX, bulletY, bullet_state
    global score_value, game_state

    player_pos = pygame.Vector2((370, 480))
    enemyImg = []
    enemyX = []
    enemyY = []
    enemyX_change = []
    enemyY_change = []
    num_of_enemies = 6

    for i in range(num_of_enemies):
        enemyImg.append(pygame.image.load('./assets/spaceship.png'))
        enemyX.append(random.randint(0, 736))
        enemyY.append(random.randint(50,160))
        enemyX_change.append(4)
        enemyY_change.append(40)
    
    bulletX = 0
    bulletY = 480
    bullet_state = "ready"
    score_value = 0
    game_state = "playing"

def player(position):
    screen.blit(playerImg, position)

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y - 15))

def is_collision(enemyX, enemyY, bulletX, bulletY):
    distance = (((enemyX - bulletX) ** 2) + ((enemyY - bulletY) ** 2)) ** 0.5
    return distance < 27

def show_score():
    score = font.render("Score: " + str(score_value), True, RED)
    screen.blit(score, (10, 560))

def game_over_screen():
    title = title_font.render("Game Over", True, WHITE)
    score_text = font.render("Score: " + str(score_value), True, WHITE)
    screen.blit(title, (220, 180))
    screen.blit(score_text, (330, 260))
    restart_button.draw(screen)
    quit_button.draw(screen)

def quit_game():
    global running
    running = False

def main_menu():
    title = title_font.render("Enemy Bomber", True, WHITE)
    screen.blit(title, (180, 150))
    start_button.draw(screen)
    quit_button.draw(screen)

# -------------------- BUTTON SETUP --------------------
start_button = Button("Start Game", 300, 300,200,50, GREY, LIGHT_GREY, lambda:reset_game())
restart_button = Button("Restart Game", 275, 330, 250,50, GREY, LIGHT_GREY, lambda:reset_game())
quit_button = Button("Quit Game",300, 420, 200, 50, GREY, LIGHT_GREY, lambda: quit_game())


# -------------------- GAME LOOP --------------------
running = True
while running:
    # Background 
    screen.fill((100,0,0))
    screen.blit(background, (0,0))
    dt = clock.tick(60) / 1000

    # Checking all events
    for event in pygame.event.get():
        # Closing event
        if event.type == pygame.QUIT:
            running = False
        
        if game_state == "menu":
            start_button.is_clicked(event)
            quit_button.is_clicked(event)
        elif game_state == "game_over":
            restart_button.is_clicked(event)
            quit_button.is_clicked(event)

    # -------------------- MENU STATE --------------------
    if game_state == "menu":
        main_menu() 

    # -------------------- PLAYING STATE --------------------
    elif game_state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_pos.x -= 300 * dt
        if keys[pygame.K_RIGHT]:
            player_pos.x += 300 * dt
        if keys[pygame.K_SPACE]:
            if bullet_state == "ready":
                bullet_sound = mixer.Sound('./assets/laser.wav')
                bullet_sound.play()
                bulletX = player_pos.x
                fire_bullet(bulletX, player_pos.y)


        # Keep player in bounds
        if player_pos.x <= 0:
            player_pos.x = 0
        elif player_pos.x >= 736:
            player_pos.x = 736

        # Ememy logic
        for i in range(num_of_enemies):
            if enemyY[i] > 440:
                game_state = "game_over"
                break

            enemyX[i] += enemyX_change[i]
            if enemyX[i] <= 0:
                enemyX_change[i] = 4
                enemyY[i] += enemyY_change[i]
            elif enemyX[i] >= 736:
                enemyX_change[i] = -4
                enemyY[i] += enemyY_change[i]

            # Collision
            collision = is_collision(enemyX[i], enemyY[i], bulletX, bulletY)
            if collision:
                explosion_sound = mixer.Sound('./assets/explosion.wav')
                explosion_sound.play()
                bulletY = 480
                bullet_state = "ready"
                score_value += 1
                enemyX[i] = random.randint(0, 736)
                enemyY[i] = random.randint(50,160)
            
            # Loading dynamic elements
            enemy(enemyX[i], enemyY[i], i)

        # Controlling Bullet Movement
        if bulletY <= 0:
            bulletY = 480
            bullet_state = "ready"

        if bullet_state == "fire":
            fire_bullet(bulletX, bulletY)
            bulletY -= bulletY_change

        # Loading elements
        player(player_pos)
        show_score()

    # -------------------- GAME OVER STATE --------------------
    elif game_state == "game_over":
        game_over_screen()

    pygame.display.update()

pygame.quit()