import pygame
import func

pygame.init()
screen = pygame.display.set_mode((800,500))
done = False


while not done:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			done = True
	screen.fill((128,128,128))

	pygame.display.flip()


