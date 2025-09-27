import pygame
class Spielfeld:
	def __init__(self, anzahl_spieler, screen):

		self.anzahl_spieler = anzahl_spieler
		self.feld = [[0 for x in range(5)]for y in range(5)]






	def start(self):

		for i in range(5):
			for j in range(5):
				self.feld[i][j] = 0

	def draw_field(self, screen):
		for i in range(5):
			for j in range(5):
				pygame.draw.rect(screen, (255, 255, 255), (100 + j*120, 100 + i*120, 100, 100))



	def print_feld(self):
		for i in range(5):
			for j in range(5):
				print(self.feld[i][j], end=" ")
			print()




