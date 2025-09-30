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

		let = "ABCDE"
		zah= "54321"
		for i in range(5):
			zahl = pygame.font.SysFont( "comicsans", 120 ).render( zah[ i ], True, (255, 255, 0) )
			screen.blit( zahl, (0, 60 + i * 120) )

			for j in range( 5 ):
				pygame.draw.rect( screen, (255, 255, 255), (100 + j*120, 100 + i*120, 100, 100))
				if i == 4:
					letter = pygame.font.SysFont( "comicsans", 120 ).render( let[ j ], True, (255, 255, 0) )
					screen.blit( letter, (120 + j * 120, 60 + 5 * 120) )


	def print_feld(self):
		for i in range(5):
			for j in range(5):
				print(self.feld[i][j], end=" ")
			print()




