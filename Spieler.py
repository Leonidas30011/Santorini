import pygame
import pygame.font


class Spieler:
	def __init__(self, farbe, name, pos=(0,0)):
		self.name = name
		self.farbe = farbe
		self.pos = pos
		self.x = pos[0]
		self.y = pos[1]

	def draw(self, screen):
		pygame.draw.circle(screen, self.farbe, (self.x, self.y), 30)


	def set_pos(self, pos):
		self.pos = pos
		self.x, self.y = pos
