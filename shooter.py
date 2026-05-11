import pygame

pygame.init()
HIEGHT_SCREEN, WIDTH_SCREEN = 1280, 720
screen = pygame.display.set_mode((HIEGHT_SCREEN, WIDTH_SCREEN))
spaceship = pygame.image.load("spaceship.png").convert()
spaceship = pygame.transform.scale(spaceship, (100,100))
spaceship.set_colorkey((255,255,255))
running = True
x= 600
y= 500
while running: #while bool is true keep the loop going
    for event in pygame.event.get(): #checks every event that happens during a frame
        if event.type == pygame.QUIT:#if user hits x/quit turn running to false to end  loop
            running = False
        keys = pygame.key.get_pressed()# moves left and right
        if keys[pygame.K_a]:
                x -= 5
        if keys[pygame.K_LEFT]:
                x -= 5
        if keys[pygame.K_d]:
             x += 5
        if keys[pygame.K_RIGHT]:
             x += 5
        #screen barrier
        if x < 0:
             x = 0
        if x > 1180:
             x = 1180
        if y < 0:
             y = 0
        if y > 620:
             y = 620

    screen.fill((0,0,0)) #sets color of screen in rgb---- (0,0,0) is black
    screen.blit(spaceship,(x,y))
    pygame.display.update()
pygame.QUIT()
