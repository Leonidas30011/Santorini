
import pygame
from Objects import Figur, Building


class Spielfeld:
	def __init__(self, screen):


		# Initialisiere mit leeren Listen statt mit 0
		self.feld = [[[] for x in range(5)] for y in range(5)]


	def draw_field(self, screen):

		let = "ABCDE"
		zah= "54321"
		for i in range(5):
			zahl = pygame.font.SysFont( "comicsans", 120 ).render( zah[ i ], True, (255, 255, 0) )
			screen.blit( zahl, (0, 60 + i * 120) )

			for j in range( 5 ):
				pygame.draw.rect( screen, (255, 255, 255), (100 + j*120, 100 + i*120, 100, 100))
				if i == 4:
					letter = pygame.font.SysFont( "comicsans", 120 ).render( let[ j ], True, (255, 255, 0) )
					screen.blit( letter, (120 + j * 120, 60 + 5 * 120) )

		for i in range(5):
			for j in range(5):
				entities = self.feld[ i ][ j ]
				for entity in entities:
					if isinstance( entity, Building.Building ):
						entity.draw( screen, 150 + i * 120, 630 - j * 120 )

					if isinstance( entity, Figur.Figur ):
						entity.draw( screen, 150 + i * 120, 630 - j * 120 )


	def print_feld(self):
		for i in range(5):
			for j in range(5):
				if len(self.feld[i][j]) == 0:
					print(".", end=" ")
				else:
					# Zeige die Namen der Entitäten auf dem Feld
					names = [e.name if hasattr(e, 'name') else str(type(e).__name__) for e in self.feld[i][j]]
					print(f"[{','.join(names)}]", end=" ")
			print()

	def get_feld(self):
		return self.feld

	def get_figur(self, posx, posy):
		entities = self.feld[ posx - 1 ][ posy - 1 ]
		for entity in entities:
			if type( entity ).__name__ == "Figur":
				return entity
		return None

	def get_figur_id(self, posx, posy):
		entities = self.feld[ posx - 1 ][ posy - 1 ]
		for entity in entities:
			if isinstance( entity, Figur.Figur ):
				return int(entity.get_id())
		return None

	def get_entity(self, posx, posy):
		return self.feld[posx-1][posy-1]

	def get_building_on_field(self, pos):
		"""Gibt das Building-Objekt auf diesem Feld zurück, falls vorhanden"""
		entities = self.feld[int(pos[0]) - 1][int(pos[1]) - 1]
		for entity in entities:
			if type(entity).__name__ == "Building":
				return entity
		return None

	def has_player_on_field(self, pos):
		"""Prüft, ob ein Spieler auf diesem Feld ist"""
		entities = self.feld[pos[0]-1][pos[1]-1]
		for entity in entities:
			if type(entity).__name__ == "Figur":
				return True
		return False

	def set_feld(self, pos, entity):
		# Füge Entity zur Liste hinzu (nicht überschreiben!)
		self.feld[pos[0]-1][pos[1]-1].append(entity)


	def delete_feld(self, pos, entity):
		if entity in self.feld[pos[0]-1][pos[1]-1]:
			self.feld[pos[0]-1][pos[1]-1].remove(entity)

	def move_entity(self, alte_pos, neue_pos, entity):
		if entity in self.feld[neue_pos[0]-1][neue_pos[1]-1]:
			if entity.classname == "Building":
				if entity.height == 4:
					print("Spieler können nur auf 3 hohen Gebäuden sein.")
		self.delete_feld(alte_pos, entity)
		self.set_feld(neue_pos, entity)

	def build(self, pos, new_building):
		"""
		Baut ein Gebäude auf dem Feld oder erhöht die Höhe eines existierenden Gebäudes
		- Wenn Feld leer ist: neues Building mit height=1 setzen
		- Wenn Building existiert: height + 1 (max 4)
		- Wenn Spieler auf Feld: nicht erlaubt
		"""
		# Prüfe, ob ein Spieler auf dem Feld ist
		if self.has_player_on_field(pos):
			print("Kann nicht bauen, wo Spieler stehen!")
			return False
		
		# Prüfe, ob bereits ein Building existiert
		existing_building = self.get_building_on_field(pos)
		
		if existing_building is None:
			# Kein Building vorhanden -> neues Building setzen
			print("Neues Building wird gebaut")
			self.set_feld(pos, new_building)
			return True
		else:
			# Building existiert -> Höhe erhöhen
			if existing_building.height < 4:
				existing_building.set_height(existing_building.height + 1)
				print(f"Building height erhöht auf {existing_building.height}")
				return True
			else:
				print("Buildings können nur maximal 4 hoch sein!")
				return False

	def check_for_winning( self ):
		for i in range(5):
			for j in range(5):
				entities = self.feld[ i ][ j ]
				for entity in entities:
					if type(entity).__name__ == "Figur":
						building = self.get_building_on_field( (i+1,j+1) )
						if building is not None and building.height == 3:
							return True
		return False
