import pygame
import pygame as pg
import re




class InputBox:
    def __init__( self, x, y, w, h, color, playerid):
        self.rect = pg.Rect( x, y, w, h )
        self.text = ''
        self.txt_surface = None
        self.active = False
        self.FONT = pg.font.Font( None, 32 )
        self.color = color
        self.txt_surface = self.FONT.render( self.text, True, self.color )
        self.playerid = playerid

    def handle_event( self, event, main ):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.rect.collidepoint( event.pos ):
                self.active = True


            else:
                self.active = False


        if event.type == pg.KEYDOWN:
            if self.active:  # Nur wenn InputBox aktiv ist
                if event.key == pg.K_BACKSPACE:
                    self.text = self.text[ :-1 ]
                    # Text-Surface NEU RENDERN nach Backspace
                    self.txt_surface = self.FONT.render( self.text, True, self.color )

                elif event.key == pg.K_RETURN:
                    if self.text:  # Nur wenn Text vorhanden
                        user_eingabe = pygame.event.Event( pygame.USEREVENT + 1, user_input=self.text )
                        pygame.event.post( user_eingabe )
                        print( f"Eingabe bestätigt: {self.text}" )
                    self.text = ''
                    # Text-Surface NEU RENDERN nach Enter
                    self.txt_surface = self.FONT.render( self.text, True, self.color )

                else:
                    self.text += event.unicode
                    # Text-Surface NEU RENDERN nach jedem Zeichen
                    self.txt_surface = self.FONT.render( self.text, True, self.color )

    def update( self ):
        # Resize the box if the text is too long.
        width = max( 200, self.txt_surface.get_width() + 10 )
        self.rect.w = width

    def draw( self, screen ):
        # Blit the text.
        screen.blit( self.txt_surface, (self.rect.x + 5, self.rect.y + 5) )
        # Blit the rect.
        pg.draw.rect( screen, self.color, self.rect, 2 )




    def get_moves( self ):
        """Gibt die Liste aller gespeicherten Züge zurück"""
        return self.zuege

    def get_move( self, index ):
        """Gibt den Zug an der Position index zurück"""
        return self.zuege[index]