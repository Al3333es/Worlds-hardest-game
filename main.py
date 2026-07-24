import pygame

# inicilization
pygame.init()
clock = pygame.time.Clock()
RUNNING = True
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
player_rect = pygame.Rect(player_pos.x, player_pos.y, 24, 24)
player_rect.center = player_pos

# enemy / enemy_stats
ENEMY_SPEED = 300
enemy_pos = pygame.Vector2(30000, 10000)
enemy_rect = pygame.Rect(0, 0, 30, 30)
enemy_rect.center = enemy_pos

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

# gameloop
while RUNNING:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            RUNNING = False

    # movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 200 * DT
    if keys[pygame.K_s]:
        player_pos.y += 200 * DT
    if keys[pygame.K_a]:
        player_pos.x -= 200 * DT
    if keys[pygame.K_d]:
        player_pos.x += 200 * DT

    player_rect.center = player_pos
    enemy_rect.center = enemy_pos

    # collision
    if player_rect.colliderect(enemy_rect):
        player_pos = pygame.Vector2(SCREEN.get_width() / 2,
                                    SCREEN.get_height() / 2)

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
                        pygame.draw.line(SCREEN, "black", (x, y), (x + TILE_SIZE, y), 3)

                    if LEVEL_MAP[row_index + 1][col_index] != 0:
                        pygame.draw.line(SCREEN, "black", (x, y + TILE_SIZE), (x + TILE_SIZE, y + TILE_SIZE), 3)

                    if LEVEL_MAP[row_index][col_index - 1] != 0:
                        pygame.draw.line(SCREEN, "black", (x, y), (x, y + TILE_SIZE), 3)

                    if LEVEL_MAP[row_index][col_index + 1] != 0:
                        pygame.draw.line(SCREEN, "black", (x + TILE_SIZE, y), (x + TILE_SIZE, y + TILE_SIZE), 3)
                    


    pygame.draw.rect(SCREEN, "red", player_rect)
    pygame.draw.rect(SCREEN, "black", player_rect, 4)

    # pygame.draw.circle(SCREEN, "blue", (300, 300), 15)
    pygame.display.flip()

    DT = clock.tick(60) / 1000

pygame.quit()
