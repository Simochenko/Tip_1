import pygame, random


pygame.init()
screen = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()


snake = [(200,200)]
dx, dy = 20, 0
food = (100, 100)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]: dx, dy = 0, -20
    if keys[pygame.K_DOWN]: dx, dy = 0, 20
    if keys[pygame.K_LEFT]: dx, dy = -20, 0
    if keys[pygame.K_RIGHT]: dx, dy = 20, 0

    new_head = (snake[0][0] + dx, snake[0][1] + dy)
    snake.insert(0, new_head)

    if new_head == food:
        food = (random.randrange(0, 400, 20), random.randrange(0, 400, 20))
    else: snake.pop()

    screen.fill((0, 0, 0))
    [
        pygame.draw.rect(screen, (0, 255, 0),(*pos, 20 , 20) )
        for pos in snake
    ]

    pygame.draw.rect(screen, (255, 0, 0), (*food, 20, 20))

    pygame.display.flip()
    clock.tick(10)