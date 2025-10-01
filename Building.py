import pygame
import pygame.font


class Building:
	def __init__(self, pos=(0,0)):

		self.farbe1 = 230,223,202
		self.farbe2 = 183,163,103
		self.farbe3 = 116,101,55
		self.farbe4 = 19,83,243
		self.x = pos[0]
		self.y = pos[1]
		self.height = 1

	def draw(self, screen):
		if self.height == 1:
			pygame.draw.rect(screen, self.farbe1, (self.x -50 , self.y - 50, 50, 50))
		elif self.height == 2:
			pygame.draw.rect( screen, self.farbe1, (self.x - 50, self.y - 50, 50, 50) )
			pygame.draw.rect(screen, self.farbe2, (self.x, self.y  -50, 50, 50))
		elif self.height == 3:
			pygame.draw.rect( screen, self.farbe1, (self.x - 50, self.y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe2, (self.x, self.y - 50, 50, 50) )
			pygame.draw.rect(screen, self.farbe3, (self.x, self.y, 50, 50))
		else:
			pygame.draw.rect( screen, self.farbe1, (self.x - 50, self.y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe2, (self.x, self.y - 50, 50, 50) )
			pygame.draw.rect( screen, self.farbe3, (self.x, self.y, 50, 50) )
			pygame.draw.rect(screen, self.farbe4, (self.x - 50, self.y, 50, 50))


	def set_pos(self, pos):
		self.x, self.y = pos

	def set_height(self, height):
		self.height = height