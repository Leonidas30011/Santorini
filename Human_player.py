from pygame.pypm import Input

from Agent import Agent
from InputBox import InputBox


class Random_player (Agent):
	def __init__(self, farbe, name):
		super().__init__(farbe, name, id)
		self.type = "Mensch"


	def agent_move(self):
		event