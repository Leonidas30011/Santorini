import pygame
import pygame.font


class Building:
	def __init__(self):

		self.farbe1 = 235, 216, 160
		self.farbe2 = 183,163,103
		self.farbe3 = 116,101,55
		self.farbe4 = 19,83,243

		self.height = 1

	def draw(self, screen, x, y):
		if self.height == 1:
			pygame.draw.rect(screen, self.farbe1, (x -50 , y - 50, 50, 50))
		elif self.height == 2:
			pygame.draw.rect( screen, self.farbe1, (x - 50, y - 50, 50, 50) )
			pygame.draw.rect(screen, self.farbe2, (x, y  -50, 50, 50))
		elif self.height == 3:
			pygame.draw.rect( screen, self.farbe1, (x - 50, y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe2, (x, y - 50, 50, 50) )
			pygame.draw.rect(screen, self.farbe3, (x, y, 50, 50))
		else:
			pygame.draw.rect( screen, self.farbe1, (x - 50, y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe2, (x, y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe3, (x, y, 50, 50) )
			pygame.draw.rect(screen, self.farbe4, (x - 50, y, 50, 50))


	def set_height(self, height):
		self.height = height