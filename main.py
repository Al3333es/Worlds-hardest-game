import pygame

# inicilization
pygame.init()
clock = pygame.time.Clock()
RUNNING = True
MENU = True
SCREEN_HEIGHT = 560
SCREEN_WIDTH = 880
DT = 0
TILE_SIZE = 40
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
START = (TILE_SIZE * 4, TILE_SIZE * 6)

# colors
PURPLE_BG = (180, 181, 254)

# player
player_pos = pygame.Vector2(START)
player_rect = pygame.Rect(player_pos.x, player_pos.y, 27, 27)
player_rect.center = player_pos

# text
basic_font = pygame.font.Font("PixeloidSans.ttf", 12)
bolt_font = pygame.font.Font("PixeloidSans.ttf", 24)

# menu / text
text = bolt_font.render("U READY?", True, (255, 255, 255))
menu_button = text.get_rect(topleft=(100, 100))

# enemy
ENEMY_SPEED = 270
enemies = [
    {
        "pos": pygame.Vector2(250, 340),
        "speed": pygame.Vector2(ENEMY_SPEED, 0),
        "rect": pygame.Rect(0, 0, 24, 24),
        "moved": 380
    },
    {
        "pos": pygame.Vector2(250, 260),
        "speed": pygame.Vector2(ENEMY_SPEED, 0),
        "rect": pygame.Rect(0, 0, 24, 24),
        "moved": 380
    },
    {
        "pos": pygame.Vector2(630, 300),
        "speed": pygame.Vector2(-ENEMY_SPEED, 0),
        "rect": pygame.Rect(0, 0, 24, 24),
        "moved": 380
    },
    {
        "pos": pygame.Vector2(630, 220),
        "speed": pygame.Vector2(-ENEMY_SPEED, 0),
        "rect": pygame.Rect(0, 0, 24, 24),
        "moved": 380
    }
]

# LEVEL map
LEVEL_MAP = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 3, 0, 0],
    [0, 0, 2, 2, 2, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 3, 3, 3, 0, 0],
    [0, 0, 2, 2, 2, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 3, 3, 3, 0, 0],
    [0, 0, 2, 2, 2, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 3, 3, 3, 0, 0],
    [0, 0, 2, 2, 2, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 3, 3, 3, 0, 0],
    [0, 0, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

while MENU:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            MENU = False
            RUNNING = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if menu_button.collidepoint(event.pos):
                    MENU = False

    SCREEN.fill((0, 0, 0))
    SCREEN.blit(text, (100, 100))
    pygame.display.flip()
    clock.tick(60)

# gameloop
while RUNNING:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            RUNNING = False

    keys = pygame.key.get_pressed()

    # movement x
    MOVE_X = 0

    if keys[pygame.K_a]:
        MOVE_X -= 130 * DT
    if keys[pygame.K_d]:
        MOVE_X += 130 * DT

    player_pos.x += MOVE_X
    player_rect.center = player_pos

    for row_index, row in enumerate(LEVEL_MAP):
        for col_index, tile in enumerate(row):
            if tile == 0:
                wall = pygame.Rect(col_index * TILE_SIZE, row_index * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if player_rect.colliderect(wall):
                    player_pos.x -= MOVE_X
                    player_rect.center = player_pos

    # movement y
    MOVE_Y = 0

    if keys[pygame.K_w]:
        MOVE_Y -= 130 * DT
    if keys[pygame.K_s]:
        MOVE_Y += 130 * DT

    player_pos.y += MOVE_Y
    player_rect.center = player_pos

    for row_index, row in enumerate(LEVEL_MAP):
        for col_index, tile in enumerate(row):
            if tile == 0:
                wall = pygame.Rect(col_index * TILE_SIZE, row_index * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if player_rect.colliderect(wall):
                    player_pos.y -= MOVE_Y
                    player_rect.center = player_pos

    # enemy movement
    for enemy in enemies:
        step = ENEMY_SPEED * DT
        enemy["pos"] += enemy["speed"] * DT
        enemy["moved"] -= step

        if enemy["moved"] <= 0:
            enemy["speed"] *= -1
            enemy["moved"] = 380

        enemy["rect"].center = enemy["pos"]

        if player_rect.colliderect(enemy["rect"]):
            player_pos = pygame.Vector2(START)
            player_rect.center = player_pos

    SCREEN.fill(PURPLE_BG)

    # everything other than border lines
    for row_index, row in enumerate(LEVEL_MAP):
        for col_index, tile in enumerate(row):
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            if tile == 1:
                # white / purple
                color = "white" if ((row_index + col_index) % 2) == 0 else (230, 230, 255)
                pygame.draw.rect(SCREEN, color, (x, y, TILE_SIZE, TILE_SIZE))
            elif tile == 2:
                # start zone
                pygame.draw.rect(SCREEN, (150, 255, 150), (x, y, TILE_SIZE, TILE_SIZE))
            elif tile == 3:
                # finish zone
                pygame.draw.rect(SCREEN, (150, 255, 150), (x, y, TILE_SIZE, TILE_SIZE))

    # border lines
    for row_index, row in enumerate(LEVEL_MAP):
        for col_index, tile in enumerate(row):
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE
            if tile == 0:
                if 0 < row_index < len(LEVEL_MAP) - 1 and 0 < col_index < len(LEVEL_MAP[row_index]) - 1:

                    if LEVEL_MAP[row_index - 1][col_index] != 0:
                        pygame.draw.line(SCREEN, "black", (x, y), (x + TILE_SIZE, y), 5)

                    if LEVEL_MAP[row_index + 1][col_index] != 0:
                        pygame.draw.line(SCREEN, "black", (x, y + TILE_SIZE), (x + TILE_SIZE, y + TILE_SIZE), 5)

                    if LEVEL_MAP[row_index][col_index - 1] != 0:
                        pygame.draw.line(SCREEN, "black", (x, y), (x, y + TILE_SIZE), 5)

                    if LEVEL_MAP[row_index][col_index + 1] != 0:
                        pygame.draw.line(SCREEN, "black", (x + TILE_SIZE, y), (x + TILE_SIZE, y + TILE_SIZE), 5)

    pygame.draw.rect(SCREEN, "red", player_rect)
    pygame.draw.rect(SCREEN, "black", player_rect, 5)

    for enemy in enemies:
        pygame.draw.circle(SCREEN, "blue", enemy["rect"].center, 10)
        pygame.draw.circle(SCREEN, "black", enemy["rect"].center, 10, 3)

    # pygame.draw.circle(SCREEN, "blue", (300, 300), 15)
    pygame.display.flip()

    DT = clock.tick(60) / 1000

pygame.quit()
