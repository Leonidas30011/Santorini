import pygame
import pygame.font


class Label:
	def __init__( self, x, y, width, height, text, color,size, case ):
		self.x = x
		self.y = y
		self.width = width
		self.height = height
		self.text_str = text  # Original-Text speichern
		self.color = color
		self.size = size
		self.font = pygame.font.SysFont( "comicsans", self.size )  # Font-Objekt speichern
		if case == 1:
			self.lines = self._wrap_text( self.text_str )
		if case == 2:
			self.lines = self.text_str

	def _wrap_text( self, text ):
		"""Teilt den Text in Zeilen auf, die in die width passen"""
		words = text.split( ' ' )
		lines = []
		current_line = ""
		
		for word in words:
			test_line = current_line + word + " "
			test_surface = self.font.render( test_line, True, self.color )
			
			if test_surface.get_width() <= self.width:
				current_line = test_line
			else:
				if current_line:  # Aktuelle Zeile speichern
					lines.append( current_line.strip() )
					current_line = word + " "
				else:  # Wort ist zu lang für eine Zeile
					lines.append( word )
					current_line = ""
		
		if current_line:  # Letzte Zeile hinzufügen
			lines.append( current_line.strip() )
		
		return lines

	def draw( self, screen ):
		y_offset = 0
		line_height = self.font.get_linesize()
		
		for line in self.lines:
			line_surface = self.font.render( line, True, self.color )
			pygame.draw.rect( screen, (0,0,0), (self.x, self.y + y_offset, self.width, line_height) )
			screen.blit( line_surface, (self.x, self.y + y_offset) )
			y_offset += line_height

	def set_text1( self, text ):
		self.text_str = text
		self.lines = self._wrap_text( self.text_str )

	def set_text2( self, text ):
		self.text_str = text
		self.lines = (self.text_str,"")

	def set_text3( self, text ):
		"""Teilt den Text in Zeilen auf, die in die width passen"""
		words = text.split( ' ' )
		lines = [ ]
		current_line = ""

		for word in words:
			test_line = current_line + word + " "
			test_surface = self.font.render( test_line, True, self.color )

			if  12 <= self.width:
				current_line = test_line
			else:
				if current_line:  # Aktuelle Zeile speichern
					lines.append( current_line.strip() )
					current_line = word + " "
				else:  # Wort ist zu lang für eine Zeile
					lines.append( word )
					current_line = ""

		if current_line:  # Letzte Zeile hinzufügen
			lines.append( current_line.strip() )

		self.lines = lines
		self.text_str = text

