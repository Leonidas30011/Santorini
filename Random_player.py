import random

from Agent import Agent


class Random_player (Agent):
	def __init__(self, farbe, name,id):
		super().__init__(farbe, name, id, "random")

	def get_move(self, possible_moves):

		move = random.choice(possible_moves)
		print(move)
		return move