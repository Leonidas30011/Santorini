import random

from Agent_Classes.Agent import Agent


class Alpha_player (Agent):
	def __init__(self, farbe, name,id):
		super().__init__(farbe, name, id, "random")

	def get_move(self, possible_moves, spielfeld):
		for move in possible_moves:
			if spielfeld.get_building_on_field( move[0] ) is not None and spielfeld.get_building_on_field( move[1] ) is not None:
				if spielfeld.get_building_on_field( move[1] ).height == 3 and spielfeld.get_building_on_field( move[0] ).height == 2:#gehe wenn möglich auf 3 hohes gebäude

					return move
				if spielfeld.get_building_on_field( move[1] ).height == 2 and spielfeld.get_building_on_field( move[0] ).height == 1: #gehe wenn niedriger auf 2 hohes
					if spielfeld.get_building_on_field(move[2]) is not None:
						if spielfeld.get_building_on_field(move[2]).height == 2: # wenn möglich bau auf 2 hohes gebäude
							return move
						if spielfeld.get_building_on_field(move[2]).height == 1: # wenn möglich bau auf 1 hohes gebäude
							return move
					return move
			if spielfeld.get_building_on_field( move[0] ) is  None and spielfeld.get_building_on_field( move[1] ) is not None:
				if spielfeld.get_building_on_field( move[1] ).height == 1:#gehe wenn möglich auf 1 hohes gebäude
					if spielfeld.get_building_on_field(move[2]) is not None:
						if spielfeld.get_building_on_field( move[2] ).height == 1: #baue wenn möglich auf ein 1 hohes gebäude
							return move
					return move

		pmove = random.choice( possible_moves )
		print( pmove )
		return pmove
'''
Bewertugngsfunktion Hierarchich sortiert:
	Gibt den möglichen Zug mit höchster Priorität zurück.
	1. Prio: Auf 3 hohes Gebäude ziehen
	2. Prio: Auf 2 hohes Gebäude ziehen
		a.  Auf 2 hohes Gebäude bauen
		b. Auf 1 hohes Gebäude bauen
	3. Prio: Auf 1 hohes Gebäude ziehen
		a. Auf 1 hohes Gebäude bauen
	
	=> Durchlaufen der möglichen Züge durch die Funktion, Ziehen auf Höchstmögliches Gebäude und bauen von Treppen um Höhen zu erreichen.
		Wenn alle möglichen Züge durch die funktion gelaufen sind, und keiner ausgeführt wurde, wird eine Random Zug gewählt
		
		Vorteile: Zugwahl anhand einsehbarer Kriterien: vermeiden einer Blackbox
		Nachteile: Es wird nicht immer der Ideale Zug gewählt, da der beste Zug als letztes in der Liste stehen könnte und deshalb nicht ausgeführt wird.
'''

