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



    def handle_event( self, event, main):


        if event.type == pg.MOUSEBUTTONDOWN:
            pass

        if event.type == pg.KEYDOWN:

            if event.key == pg.K_RETURN:
                eve = pg.event.Event( pg.USEREVENT, playerid=self.playerid, zug=self.text )
                pg.event.post( eve )
                self.text = ''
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