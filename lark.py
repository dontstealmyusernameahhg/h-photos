import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
done = False
while not done:
    for event in pygame.event.get():
        print("Event loop running...")  # This will print to the terminal
        if event.type == pygame.QUIT:
            done = True

        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(100, 100, 200, 150))
        pygame.display.flip()
    
    pygame.quit()