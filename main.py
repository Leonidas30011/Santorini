import pygame
import button

pygame.init()

height = 800
width = 1000
win_size = (width, height)
screen = pygame.display.set_mode(win_size)



run = True
while run:
	pygame.time.delay(100)
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run = False


	exit_button = button.Button(0, 0, 100, 70,"Exit", (255, 0, 0))
	label = pygame.font.SysFont("comicsans", 150).render("Santorini", 1000, (255, 255, 0))
	zwei_spieler_button = button.Button(width/2 - 150, height/2, 300, 60,"2 Spieler", (133, 58, 100))
	drei_spieler_button = button.Button(width/2 - 150, height/2 + 10 + zwei_spieler_button.height, 300, 60,"3 Spieler", (133, 58, 100))

	exit_button.draw(screen)
	screen.blit(label, (width/2 - 325, 100))
	zwei_spieler_button.draw(screen)
	drei_spieler_button.draw(screen)
	pygame.display.update()

	for event in pygame.event.get():
		if event.type == pygame.MOUSEBUTTONDOWN:
			pos = pygame.mouse.get_pos()
			if exit_button.is_clicked(pos):
				pygame.display.quit()

			if zwei_spieler_button.is_clicked(pos):
				print("2 Spieler")
				zwei_spieler_button.set_clicked()
			if drei_spieler_button.is_clicked(pos):
				print("3 Spieler")
				drei_spieler_button.set_clicked()

	pygame.display.update()

pygame.display.quit()