

import pygame

import Button
from InputBox import InputBox
from Spieler import Spieler
from Spielfeld import Spielfeld


def position( x, y ): #übersetzt feld in pixel
	y = 750 - y * 120 # 5*120=600
	if type(x ) == "str":
		x = 150 + ((ord( x)) - 65) * 120
	elif type(x) == int:
		x = 150 + x * 120
	return x, y

def schachnotation_to_xy(text): # übersetzt notation in feld
	buchstabe = text[0].lower()           # macht a,b,c,d,e robust
	x = ord(buchstabe) - ord('a') + 1     # 'a' → 1, 'b' → 2 ...
	y = int(text[1])     # Zahl direkt übernehmen
	print(text,x,y)
	return x, y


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

	anzahl_spieler = 2

	spielfeld = Spielfeld( anzahl_spieler, screen )
	spielfeld.start()

	input_box1 = InputBox( 800, 100, 100, 32 , anzahl_spieler)
	input_box1.COLOR_INACTIVE = (0, 0, 255)
	input_boxes = [input_box1]

	zuege = []
	Spielers = []
	runde_count = 0
	farben = ["red", "blue", "green"]
	namen = ["A", "B", "C"]

	for i in range(anzahl_spieler):
		spieler = Spieler( farben[ i ], namen[ i ], position( 1-1, i + 1 ) )
		print(spieler.name,spieler.x,spieler.y)
		Spielers.append( spieler )


	is_turn = Spielers[0]

	spielfeld.print_feld()

	user_eingabe = pygame.USEREVENT + 1



	run = True
	while run:
		pygame.time.delay( 60 )
		screen.fill( (0, 0, 0) )



		exit_button.draw( screen )
		spielfeld.draw_field( screen )

		for spieler in Spielers:
			spieler.draw( screen )
		for box in input_boxes:
			box.update()
		for box in input_boxes:
			box.draw( screen )

		for event in pygame.event.get():

			if event.type == user_eingabe:
				if runde_count % anzahl_spieler == 0:
					is_turn = Spielers[ runde_count % anzahl_spieler ]

				if runde_count != 0 and ((anzahl_spieler / runde_count) >= (1 / 2)):  # midgame
					print(f"runde:{ runde_count}")
					tupel = schachnotation_to_xy( input_box1.get_move( runde_count ) )
					is_turn.set_pos( position( tupel[ 0 ], tupel[ 1 ] ) )
					runde_count += 1

				else:
					try:
						if  anzahl_spieler / runde_count <= 1 / 2:  # erstes setzten der figuren
							tupel = schachnotation_to_xy( input_box1.get_move( runde_count ) )
							is_turn.set_pos( position( tupel[ 0 ], tupel[ 1 ] ) )
							runde_count += 1
					except:
						if runde_count == 0:
							tupel = schachnotation_to_xy( input_box1.get_move( runde_count ) )
							is_turn.set_pos( position( tupel[0], tupel[1]) )
							runde_count += 1


			if event.type == pygame.QUIT:
				run = False
			for box in input_boxes:
				box.handle_event( event, main)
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
