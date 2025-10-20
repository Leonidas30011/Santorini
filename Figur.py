import pygame
import pygame.font
import Agent


class Figur:
	def __init__(self,  farbe, id ):

		self.id = int(id)
		self.farbe = farbe

	def draw( self, screen,x,y):
		pygame.draw.circle(screen, self.farbe, (x, y), 30)



	def get_id(self):
		return int(self.id)
