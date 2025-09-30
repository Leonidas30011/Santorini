

import pygame

import Button
from InputBox import InputBox
from Spieler import Spieler
from Spielfeld import Spielfeld


def position( x, y ): #übersetzt schach notation in x,y
	y = 750 - y * 120 # 5*120=600
	x = 150 + ((ord( x)) - 65) * 120
	return (x, y)


def menu( width, height ):
	win_size = (width, height)
	screen = pygame.display.set_mode( win_size )
	pygame.display.set_caption( "Santorini" )

	exit_button = Button.Button( 0, 0, 100, 70, "Exit", (255, 0, 0) )
	label = pygame.font.SysFont( "comicsans", 150 ).render( "Santorini", 1000, (255, 255, 0) )
	zwei_spieler_button = Button.Button( width / 2 - 150, height / 2, 300, 60, "2 Spieler", (133, 58, 100) )
	drei_spieler_button = Button.Button( width / 2 - 150, height / 2 + 10 + zwei_spieler_button.height, 300, 60,
	                                     "3 Spieler", (133, 58, 100) )

	while True:
		pygame.time.delay( 60 )

		exit_button.draw( screen )
		screen.blit( label, (width / 2 - 325, 100) )
		zwei_spieler_button.draw( screen )
		drei_spieler_button.draw( screen )

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
			if event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()

				if exit_button.is_clicked( pos ):
					pygame.display.quit()

				if zwei_spieler_button.is_clicked( pos ):
					zwei_spieler( screen, exit_button )

				if drei_spieler_button.is_clicked( pos ):
					#drei_spieler()
					pass

		pygame.display.update()


def zwei_spieler( screen, exit_button ):
	screen.fill( (0, 0, 0) )
	pygame.display.set_caption( "Santorini" )

	spielfeld = Spielfeld( 2, screen )
	spielfeld.start()

	input_box1 = InputBox( 800, 100, 100, 32 )
	input_box2 = InputBox( 800, 150, 100, 32 )

	input_box1.COLOR_INACTIVE = (0, 0, 255)
	input_box2.COLOR_INACTIVE = (255, 0,0)

	input_boxes = [input_box1, input_box2]


	spielerA = Spieler( "red", "A", position("E", 5) )
	spielerB = Spieler( "blue", "B", position("D", 2) )
	spielfeld.print_feld()
	run = True
	while run:
		pygame.time.delay( 60 )
		screen.fill( (0, 0, 0) )

		exit_button.draw( screen )
		spielfeld.draw_field( screen )
		spielerA.draw( screen )
		spielerB.draw( screen )

		for box in input_boxes:
			box.update()
		for box in input_boxes:
			box.draw( screen )

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
			for box in input_boxes:
				box.handle_event( event )
			if event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()
				if exit_button.is_clicked( pos ):
					pygame.quit()
		pygame.display.update()


def main():
	pygame.init()
	pygame.font.init()

	menu( 1000, 800 )

	pygame.quit()


if __name__ == "__main__":
	main()
