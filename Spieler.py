import pygame
import pygame.font


class Spieler:
	def __init__(self, farbe, name, pos=(0,0)):
		self.name = name
		self.farbe = farbe
		self.x, self.y = pos

	def draw(self, screen):
		pygame.draw.circle(screen, self.farbe, (self.x, self.y), 30)
