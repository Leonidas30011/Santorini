import random
import  time

from Agent_Classes.Agent import Agent


class Alpha_player (Agent):
	def __init__(self, farbe, name,id):
		super().__init__(farbe, name, id, "random")

	def get_move(self, possible_moves, spielfeld):

		bewertungsliste = []
		aaa = 12345
		for move in possible_moves:
			if spielfeld.get_building_on_field( move[0] ) is not None and spielfeld.get_building_on_field( move[1] ) is not None:
				if spielfeld.get_building_on_field( move[1] ).height == 3 and spielfeld.get_building_on_field( move[0] ).height == 2:#gehe wenn möglich auf 3 hohes gebäude

					aaa= 9

				elif spielfeld.get_building_on_field( move[1] ).height == 2 and spielfeld.get_building_on_field( move[0] ).height == 1: #gehe wenn niedriger auf 2 hohes
					if spielfeld.get_building_on_field(move[2]) is not None:
						if spielfeld.get_building_on_field(move[2]).height == 2: # wenn möglich bau auf 2 hohes gebäude

							aaa= 8

						elif spielfeld.get_building_on_field(move[2]).height == 1: # wenn möglich bau auf 1 hohes gebäude

							aaa= 7

					else:
						aaa= 6

				elif  spielfeld.get_building_on_field( move[1] ).height ==  spielfeld.get_building_on_field( move[0] ).height : #gehe wenn aufsteigen nicht möglich auf gleich hohes
					if spielfeld.get_building_on_field(move[2]) is not None:
						if spielfeld.get_building_on_field(move[2]).height == 2: # wenn möglich bau auf 2 hohes gebäude

							aaa= 5

						elif spielfeld.get_building_on_field(move[2]).height == 1: # wenn möglich bau auf 1 hohes gebäude

							aaa= 4

					else:
						aaa= 3
				else:
					aaa= 0

			elif spielfeld.get_building_on_field( move[0] ) is  None and spielfeld.get_building_on_field( move[1] ) is not None:
				if spielfeld.get_building_on_field( move[1] ).height == 1:#gehe wenn möglich auf 1 hohes gebäude
					if spielfeld.get_building_on_field(move[2]) is not None:
						if spielfeld.get_building_on_field( move[2] ).height == 1: #baue wenn möglich auf ein 1 hohes gebäude

							aaa= 2


					else:
						aaa= 1
			else:
				aaa= 0

			bewertungsliste.append( aaa)



		#if  len(bewertungsliste) == len(possible_moves):
		#	print("gut vallah")
		if max(bewertungsliste) == 0:
			pmove = random.choice(possible_moves)
			print(pmove, "Gewicht: 0")
		else:
			index = bewertungsliste.index(max(bewertungsliste))
			pmove = possible_moves[index]
			print( pmove, "Gewicht: ", bewertungsliste[index] )


		return pmove


