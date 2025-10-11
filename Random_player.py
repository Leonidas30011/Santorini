from Agent import Agent
class Random_player (Agent):
	def __init__(self, farbe, name):
		super().__init__(farbe, name, id)
		self.type = "Random"