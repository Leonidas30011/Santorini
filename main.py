
import pygame

import Figur
import Label
from Agent import Agent
import Button
from InputBox import InputBox
from Spielfeld import Spielfeld
import Building
import re
import time

def is_turn(agents, runde_count , anzahl_spieler):
	if anzahl_spieler == 2 :
		if runde_count < 2:
			return agents[0]
		if runde_count < 4:
			return agents[1]
	if anzahl_spieler == 3:
		if runde_count < 2:
			return agents[ 0 ]
		if runde_count < 4:
			return agents[ 1 ]
		if runde_count < 6:
			return agents[ 2 ]


	current_index = runde_count % len( agents )
	return agents[ current_index ]

def valid_move_syntax(move_string):
	# Regex-Pattern für gültige Felder (a-e und 1-5)
	field_pattern = r'[a-eA-E][1-5]'

	# Muster für die verschiedenen Eingabeformate
	patterns = {
		'start_only': rf'^({field_pattern})$',  # z.B. "a1"
		'start_ziel': rf'^({field_pattern})-({field_pattern})$',  # z.B. "a1-b2"
		'full_move': rf'^({field_pattern})-({field_pattern}),({field_pattern})$'  # z.B. "a1-b2-e5"
	}

	# Prüfen, welches Muster passt
	for pattern_name, pattern in patterns.items():
		match = re.match( pattern, move_string )
		if match:
			return (True, None)

	# Fehlermeldungen für verschiedene Fehlertypen
	if not move_string:
		return (False, "Eingabe ist leer")

	# Prüfe auf ungültige Buchstaben oder Zahlen
	if re.search( r'[f-zF-Z]', move_string ):
		return (False, "Ungültiger Buchstabe: Nur a-e erlaubt")

	if re.search( r'[6-9]|0', move_string ):
		return (False, "Ungültige Zahl: Nur 1-5 erlaubt")

	# Allgemeiner Formatfehler
	return (False, "Ungültiges Format. Erwarte: a1, a1-b2 oder a1-b2-e5")


def validate_move_rules(start, ziel, build, feld, agent, runde_count):
	if start == 0:
		print("Startfeld ist None")
		return False
	start_x = start[0]
	start_y = start[1]

	if ziel != (0,0):

		ziel_x = ziel[0]
		ziel_y = ziel[1]
		if abs( start_x - ziel_x ) > 1 or abs( start_y - ziel_y ) > 1:  # Distanz zwischen feldern
			print("Feld ist zu weit")
			return False
		if feld.get_figur_id( start_x, start_y ) != agent.id:  # Startfeld beinhaltet nicht eigene Figur
			print("Startfeld beinhaltet keine eigene Figur")

			print(agent.id)
			print(feld.get_figur_id( start_x, start_y ))
			return False
		if isinstance( feld.get_figur( ziel_x, ziel_y ), Figur.Figur ):
			print("Zielfeld beinhaltet Figur")
			return False

		if build !=(0,0):
			build_x = build[0]
			build_y = build[1]
			if abs( ziel_x - build_x ) > 1 or abs( ziel_y - build_y ) > 1:
				print("Baufeld ist zu weit")
				return False

			if feld.get_figur( build_x, build_y ) is not None:  # Baufeld beinhaltet irgendeine Figur
				print("Baufeld beinhaltet eine Figur")
				print(feld.get_figur( build_x, build_y ))
				return False

			if feld.get_building_on_field(ziel) is not None:
				if feld.get_building_on_field( ziel).height == 4:  # Turm 4 hoch, kein gülziges Zielfeld
					return False
			if feld.get_building_on_field(build) is not None:
				if feld.get_building_on_field( build ).height == 4:  # Turm ist schon 4 hoch
					return False


		else:
			print("Baufeld ist None")
		# if gewinnender zug:
		# 	    return gewonnen

	else:
		print("Zielfeld ist None")
		if runde_count < 6:
			print( "Platzier züge" )


	return True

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
	if text != 0:
		buchstabe = text[0].lower()           # macht a,b,c,d,e robust
		x = ord(buchstabe) - ord('a') +1   # 'a' → 1, 'b' → 2 ...
		y = int(text[1])     # Zahl direkt übernehmen
		return x , y
	return 0, 0

def move_decode(move):
	print( f"Eingabe in move_decode: {move}" )  # Debug-Ausgabe
	if len( move ) == 2:  # Für Eingaben wie "c1"
		start = move[0:2]
		ziel = 0
		build = 0

	elif len( move ) == 5:  # Für Eingaben wie "c1-d3"
		start = move[ 0:2 ]  # Nimmt die ersten zwei Zeichen (z.B. "c1")
		ziel = move[ 3:5 ]  # Nimmt die letzten zwei Zeichen (z.B. "d3")
		build = 0


	elif len( move ) == 8:  # Für Eingaben wie "c1-d3-e4"
		start = move[ 0:2 ]
		ziel = move[ 3:5 ]
		build = move[ 6:8 ]
	else:
		print("Fehlerhafte Eingabe!")
		return None
	return start, ziel, build






def menu( width, height ):
	win_size = (width, height)
	screen = pygame.display.set_mode( win_size )
	pygame.display.set_caption( "Santorini" )

	exit_button = Button.Button( 0, 0, 100, 70, "Exit", (255, 0, 0) )
	title = pygame.font.SysFont( "comicsans", 150 ).render( "Santorini", 1000, (255, 255, 0) )
	label = pygame.font.SysFont( "comicsans", 50 ).render( "Wähle die Spieler", 1000, (255, 255, 0) )
	human_one = Button.Button( width / 2 - 150, height / 2, 300, 60, "1. Mensch", (133, 58, 100) )
	human_two = Button.Button( width / 2 - 150, height / 2 + 10 + human_one.height, 300, 60, "2. Mensch", (133, 58, 100) )
	human_three = Button.Button( width / 2 - 150, height / 2 + 20 + human_one.height + human_two.height, 300, 60,"3. Mensch", (133, 58, 100) )
	random_agent1 = Button.Button( width / 2 - 150, height / 2 + 30 + human_one.height + human_two.height + human_three.height, 300, 60,"1. Random Agent", (133, 58, 100) )
	random_agent2 = Button.Button( width / 2 - 150, height / 2 + 40 + human_one.height + human_two.height + human_three.height + random_agent1.height, 300, 60,"2. Random Agent", (133, 58, 100) )

	start_button =  Button.Button(width / 2 + 200, height / 2 + 100, 200, 60, "Start", (0, 136, 0))

	ausgabe_label = Label.Label(width /2 + 200, height - 200, 200, 60, "Ausgabe", (0, 136, 0),20)

	while True:
		pygame.time.delay( 60 )
		screen.fill( (0, 0, 0) )

		exit_button.draw( screen )
		screen.blit( title, (width / 2 - 325, 100) )
		screen.blit( label, (width / 2 - 150, 300) )
		ausgabe_label.draw(screen)

		human_one.draw( screen )
		human_two.draw( screen )
		human_three.draw( screen )
		random_agent1.draw( screen )
		random_agent2.draw( screen )

		start_button.draw(screen)




		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
			if event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()

				if exit_button.is_clicked( pos ):
					pygame.display.quit()

				anzahl_spieler = 0
				if start_button.is_clicked(pos):
					if human_one.clicked == True:
						anzahl_spieler +=  1
					if human_two.clicked == True:
						anzahl_spieler += 1
					if human_three.clicked == True:
						anzahl_spieler += 1
					if random_agent1.clicked == True:
						anzahl_spieler += 1
					if random_agent2.clicked == True:
						anzahl_spieler += 1

					if anzahl_spieler > 3:
						ausgabe_label.set_text("Du kannst maximal 3 Spieler einladen!")
					elif anzahl_spieler < 2:
						ausgabe_label.set_text("Du musst mindestens 2 Spieler einladen!")
					else:
						agents_names = []
						for button in [human_one, human_two, human_three, random_agent1, random_agent2]:
							if button.clicked == True:
								agents_names.append(button.text_str)

							farben = [ (255, 0, 0), (0, 255, 0), (0, 0, 255) ]
							agents = []
						for i, agent_name in enumerate( agents_names ):
							if "Random" in agent_name:
								agent = Agent( farben[ i ], f"Random {i + 1}", i + 1, "random" )
							if "Mensch" in agent_name:
								agent = Agent( farben[ i ], f"Mensch {i + 1}", i + 1, "human" )
							agents.append( agent )
							print(agent.name)
							print(agent.id)
						game( screen, exit_button, agents)
						return


				if human_one.is_clicked( pos ):
					if human_one.clicked == False:
						human_one.color = (0, 136, 0)
						human_one.clicked = True
					else:
						human_one.color = (133, 58, 100)
						human_one.clicked = False

				if human_two.is_clicked( pos ):
					if human_two.clicked == False:
						human_two.color = (0, 136, 0)
						human_two.clicked = True
					else:
						human_two.color = (133, 58, 100)
						human_two.clicked = False

				if human_three.is_clicked( pos ):
					if human_three.clicked == False:
						human_three.color = (0, 136, 0)
						human_three.clicked = True
					else:
						human_three.color = (133, 58, 100)
						human_three.clicked = False

				if random_agent1.is_clicked( pos ):
					if random_agent1.clicked == False:
						random_agent1.color = (0, 136, 0)
						random_agent1.clicked = True
					else:
						random_agent1.color = (133, 58, 100)
						random_agent1.clicked = False

				if random_agent2.is_clicked( pos ):
					if random_agent2.clicked == False:
						random_agent2.color = (0, 136, 0)
						random_agent2.clicked = True
					else:
						random_agent2.color = (133, 58, 100)
						random_agent2.clicked = False





		pygame.display.update()


def game( screen, exit_button, agents ):
	width = screen.get_width()
	screen.fill( (0, 0, 0) )
	pygame.display.set_caption( "Santorini" )
	input_boxes = []
	y_pos = 100
	anzahl_spieler = 0
	for agent in agents:
		if agent.type == "human":
			box = InputBox( width / 2 + 250, y_pos, 250, 50, agent.farbe, agent.id )
			input_boxes.append( box )
			y_pos += 60
			anzahl_spieler += 1

	spielfeld = Spielfeld(  screen )
	user_eingabe = pygame.USEREVENT + 1
	runde_count = 0

	new_building = Building.Building()
	new_building.set_height(3)
	temp_pos = (0,0)
	spielfeld.build(temp_pos, new_building)

	current_player = Label.Label( 120, 30, 200, 60, "Aktueller Spieler:", (0, 136, 0),20)
	run = True
	while run:
		pygame.time.delay( 60 )
		screen.fill( (0, 0, 0) )
		exit_button.draw( screen )
		spielfeld.draw_field( screen )
		for input_box in input_boxes:
			input_box.draw( screen )




		is_turn_agent = is_turn( agents, runde_count , anzahl_spieler)

		current_player.set_text( f"Aktueller Spieler: {is_turn_agent.name}" )
		current_player.draw(screen)


		for event in pygame.event.get():
			# eingabe = input("Welches Feld soll gezogen werden?")
			if event.type == user_eingabe:

				input_move = event.user_input
				print(f"Eingabe in Gameschleife ankommend: {input_move}")

				# prüfe eingabe auf syntax
				if valid_move_syntax( input_move ):
					move = move_decode( input_move )
					start_x = schachnotation_to_xy( move[ 0 ] )[ 0 ]
					start_y = schachnotation_to_xy( move[ 0 ] )[ 1 ]
					start = start_x, start_y
					print(move)
					ziel_x= schachnotation_to_xy( move[ 1 ] )[0]
					ziel_y = schachnotation_to_xy( move[ 1 ] )[1]
					ziel = ziel_x, ziel_y
					build_x = schachnotation_to_xy( move[ 2 ] )[0]
					build_y = schachnotation_to_xy( move[ 2 ] )[1]
					build = build_x, build_y

					# prüfe eingabe auf regeln
					if validate_move_rules(start, ziel, build, spielfeld, is_turn_agent, runde_count):
						if move[1] != 0:
							spielfeld.move_entity(start, ziel, spielfeld.get_figur(start_x, start_y) )
							if spielfeld.check_for_winning():
								print(f"Gewonnen hat Spieler {is_turn_agent.name}!")
								time.sleep(10)
								main()

							if move[2] != 0:
								new_building = Building.Building()
								spielfeld.build(build, new_building)
						else:
							spielfeld.set_feld(start, Figur.Figur(is_turn_agent.farbe,is_turn_agent.id))
					else:
						print("Eingabe ist nicht möglich!")
						continue

				else:
					print("Eingabe ist nicht korrekt!")
					continue

			# wenn nicht, neue eingabe!
			# sonst zug ausführen

				runde_count += 1


			if event.type == pygame.QUIT:
				run = False
				pygame.display.quit()

			if event.type == pygame.MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()

				if exit_button.is_clicked( pos ):
					run = False
					pygame.display.quit()

			for input_box in input_boxes:
				input_box.handle_event( event, main )

		pygame.display.update()



def main():
	pygame.init()
	pygame.font.init()

	menu( 1000, 800 )

	pygame.quit()


if __name__ == "__main__":
	main()
