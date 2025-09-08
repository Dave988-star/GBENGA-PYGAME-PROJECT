import pygame, sys
pygame.init()

W, H = 800, 700
window = pygame.display.set_mode((W, H))
pygame.display.set_caption("pong game")
x, y, dx, dy, r = W//2, H//2, 5, 5, 15
paddle = pygame.Rect(W//2-35, H-15, 75, 5)  # NEW paddle

clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: sys.exit()

    x += dx; y += dy

    # Bounce off walls
    if x-r <= 0 or x+r >= W: dx = -dx
    if y-r <= 0 or y+r >= H: dy = -dy
    if pygame.Rect(x-r,y-r,2*r,2*r).colliderect(paddle): dy = -dy  # NEW bounce off paddle

    # Move paddle with keys (NEW)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0: paddle.move_ip(-7.5,0)
    if keys[pygame.K_RIGHT] and paddle.right < W: paddle.move_ip(7.5,0)

    window.fill((0,0,255))
    pygame.draw.circle(window,(0,255,0),(x,y),r)
    pygame.draw.rect(window,(255,0,0),paddle)  # NEW draw paddle
    pygame.display.flip()
    clock.tick(60) 