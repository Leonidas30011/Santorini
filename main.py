
import pygame
from Building import Building
import Button
from InputBox import InputBox
from Spieler import Spieler
from Spielfeld import Spielfeld


def position( x, y ): #übersetzt feld in pixel
	y = 750 - y * 120 # 5*120=600
	if type(x ) == "str":
		x = 150 + ((ord( x)) - 65) * 120
	elif type(x) == int:
		x = 30 + x * 120
	return x, y

def reverse_position( x,y ):#übersetzt pixel in feld
	y = 750/120 - y/120
	x =  x/120 - 30/120
	return int(x), int(y)

def schachnotation_to_xy(text):# übersetzt notation in feld
	print(f"text ankommend in schachnotation {text}")
	buchstabe = text[0].lower()           # macht a,b,c,d,e robust
	x = ord(buchstabe) - ord('a')  +1  # 'a' → 1, 'b' → 2 ...
	y = int(text[1])     # Zahl direkt übernehmen
	return x , y

def move_decode(move):
	print( f"Eingabe in move_decode: {move}" )  # Debug-Ausgabe
	if len( move ) == 2:  # Für Eingaben wie "c1"
		return move  # Gibt den kompletten String zurück

	elif len( move ) == 5:  # Für Eingaben wie "c1-d3"
		start = move[ 0:2 ]  # Nimmt die ersten zwei Zeichen (z.B. "c1")
		ziel = move[ 3:5 ]  # Nimmt die letzten zwei Zeichen (z.B. "d3")
		return start, ziel

	elif len( move ) == 8:  # Für Eingaben wie "c1-d3-e4"
		start = move[ 0:2 ]
		ziel = move[ 3:5 ]
		build = move[ 6:8 ]
		return start, ziel, build
	return None


def menu( width, height ):
	win_size = (width, height)
	screen = pygame.display.set_mode( win_size )
	pygame.display.set_caption( "Santorini" )

	exit_button = Button.Button( 0, 0, 100, 70, "Exit", (255, 0, 0) )
	label = pygame.font.SysFont( "comicsans", 150 ).render( "Santorini", 1000, (255, 255, 0) )
	zwei_spieler_button = Button.Button( width / 2 - 150, height / 2, 300, 60, "2 Spieler", (133, 58, 100) )
	drei_spieler_button = Button.Button( width / 2 - 150, height / 2 + 10 + zwei_spieler_button.height, 300, 60, "3 Spieler", (133, 58, 100) )
	one_v_random_button = Button.Button( width / 2 - 150, height / 2 + 20 + zwei_spieler_button.height + drei_spieler_button.height, 300, 60,"1 v random", (133, 58, 100) )

	while True:
		pygame.time.delay( 60 )

		exit_button.draw( screen )
		screen.blit( label, (width / 2 - 325, 100) )
		zwei_spieler_button.draw( screen )
		drei_spieler_button.draw( screen )
		one_v_random_button.draw( screen )

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
			if event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()

				if exit_button.is_clicked( pos ):
					pygame.display.quit()

				if zwei_spieler_button.is_clicked( pos ):
					game( screen, exit_button,2 )

				if drei_spieler_button.is_clicked( pos ):
					game( screen, exit_button,3)

				if one_v_random_button.is_clicked( pos ):
					game( screen, exit_button,1 )

		pygame.display.update()


def game( screen, exit_button, anzahl_spieler ):

	screen.fill( (0, 0, 0) )
	pygame.display.set_caption( "Santorini" )
	spielfeld = Spielfeld( anzahl_spieler, screen )
	if anzahl_spieler == 1:
		pygame.display.set_caption( "Santorini RANDOM MODE" )




	input_box1 = InputBox( 800, 100, 100, 32 , anzahl_spieler)
	input_box1.COLOR_INACTIVE = (0, 0, 255)
	input_boxes = [input_box1]


	Spielers = []
	runde_count = 0
	farben = ["red", "blue", "green"]
	namen = ["A", "B", "C"]
	all_buildings = [ ]
	user_eingabe = pygame.USEREVENT + 1

	run = True
	while run:
		pygame.time.delay( 60 )
		screen.fill( (0, 0, 0) )
		exit_button.draw( screen )
		spielfeld.draw_field( screen )

		for building in all_buildings:
			building.draw(screen)
		for spieler in Spielers:
			spieler.draw( screen )
		for box in input_boxes:
			box.update()
		for box in input_boxes:
			box.draw( screen )

		for event in pygame.event.get():

			if event.type == user_eingabe:

				move = move_decode( input_box1.get_move( runde_count ) )
				print (f"move und runde nr:{move, runde_count}")
				try:
					start = move[0]

				except: pass
				try:
					ziel = move[1]
				except: pass
				try:
					build = move[2]
				except: pass

				if  len(input_box1.get_move( runde_count )) == 2:
					start = move
					print(f"start: {start}")
					start_position = schachnotation_to_xy( start )
					spieler = Spieler( farben[ runde_count % anzahl_spieler ], namen[ runde_count % anzahl_spieler],
					                   position( start_position[ 0 ], start_position[ 1 ] ) )
					Spielers.append( spieler )
					spielfeld.set_feld( start_position, spieler )

				for figur in Spielers:


					if len(input_box1.get_move( runde_count )) == 5:
						print(f"start-ziel: {start, ziel}")

						if reverse_position(figur.pos[0],figur.pos[1]) == schachnotation_to_xy(start):
							print(f"start: {start}")
							print(f"ziel: {ziel}")
							ziel_position = schachnotation_to_xy( ziel )
							start_position = schachnotation_to_xy( start )

							figur.set_pos(position(ziel_position[0],ziel_position[1]))

							spielfeld.move_entity(start_position,ziel_position, figur)


					if len(input_box1.get_move( runde_count )) == 8:
						print(f"start-ziel-build: {start, ziel, build}")

						if reverse_position(figur.pos[0],figur.pos[1]) == schachnotation_to_xy(start):
							print(f"start: {start}")
							print(f"ziel: {ziel}")
							ziel_position = schachnotation_to_xy( ziel )
							start_position = schachnotation_to_xy( start )
							build_position = schachnotation_to_xy( build )

							figur.set_pos(position(ziel_position[0],ziel_position[1]))
							building = Building(position(build_position[0],build_position[1]))
							all_buildings.append(building)
							spielfeld.move_entity(start_position,ziel_position, figur)
							spielfeld.build(build_position, building)


				runde_count += 1
				spielfeld.print_feld()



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
