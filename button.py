import pygame
import pygame.font


class Button:

	def __init__(self, x, y, width, height, text, color):
		self.x = x
		self.y = y
		self.width = width
		self.height = height
		self.text = text
		self.color = color
		self.clicked = False

	def get_width(self):
		return self.width

	def set_clicked(self):
		self.clicked = False

	def draw(self, screen):

		pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
		self.text = pygame.font.SysFont("comicsans", 40).render(self.text, 1, (0, 0, 0))
		screen.blit( self.text, self.text.get_rect(center=(self.x + self.width/2, self.y + self.height/2)))

	def is_clicked(self, pos):
		if self.x < pos[0 ] < self.x + self.width and self.y < pos[1 ] < self.y + self.height:
			print("clicked")
			return True
		return False


