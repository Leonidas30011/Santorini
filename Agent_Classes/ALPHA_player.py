import random

from Agent_Classes.Agent import Agent


class Alpha_player (Agent):
	def __init__(self, farbe, name,id):
		super().__init__(farbe, name, id, "random")

	def get_move(self, possible_moves, spielfeld):
		for move in possible_moves:
			if spielfeld.get_building_on_field( move[0] ) is not None and spielfeld.get_building_on_field( move[1] ) is not None:
				if spielfeld.get_building_on_field( move[1] ).height == 3 and spielfeld.get_building_on_field( move[0] ).height == 2:
					return move


		pmove = random.choice(possible_moves)
		print(pmove)
		return pmove