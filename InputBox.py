import pygame
import pygame as pg
import re




class InputBox:
    def __init__( self, x, y, w, h, anzahl_spieler ):
        self.rect = pg.Rect( x, y, w, h )
        self.text = ''
        self.txt_surface = None
        self.active = False
        self.FONT = pg.font.Font( None, 32 )
        self.anzahl_spieler = anzahl_spieler
        self.current_player_index = 0

        # Spielerfarben definieren (normale und hellere Version)
        self.player_colors = {
            0: {  # Spieler A (Rot)
                'active': pg.Color( 255, 0, 0 ),  # Kräftiges Rot
                'inactive': pg.Color( 255, 128, 128 )  # Helles Rot
            },
            1: {  # Spieler B (Blau)
                'active': pg.Color( 0, 0, 255 ),  # Kräftiges Blau
                'inactive': pg.Color( 128, 128, 255 )  # Helles Blau
            },
            2: {  # Spieler C (Grün) - nur für 3-Spieler-Modus
                'active': pg.Color( 0, 255, 0 ),  # Kräftiges Grün
                'inactive': pg.Color( 128, 255, 128 )  # Helles Grün
            }
        }

        self.update_colors()
        self.txt_surface = self.FONT.render( self.text, True, self.color )
        self.zuege = []

    def update_colors( self ):
        """Aktualisiert die Farben basierend auf dem aktuellen Spieler"""
        self.COLOR_ACTIVE = self.player_colors[ self.current_player_index ][ 'active' ]
        self.COLOR_INACTIVE = self.player_colors[ self.current_player_index ][ 'inactive' ]
        self.color = self.COLOR_ACTIVE if self.active else self.COLOR_INACTIVE

    def next_player( self ):
        """Wechselt zum nächsten Spieler"""
        self.current_player_index = (self.current_player_index + 1) % self.anzahl_spieler
        self.update_colors()

    def validate(self, text: str ) -> bool:
        pattern = re.compile( r'^([a-e][1-5](?:-[a-e][1-5])?)(,([a-e][1-5](?:-[a-e][1-5])?))*$' )
        return bool( pattern.match( text ) )

    def handle_event( self, event, main):


        if event.type == pg.MOUSEBUTTONDOWN:
            if self.rect.collidepoint( event.pos ):
                self.active = not self.active
            else:
                self.active = False
            self.update_colors()  # Statt direkter Farbzuweisung

        if event.type == pg.KEYDOWN:
            if self.active:
                if event.key == pg.K_RETURN:
                    if self.validate(self.text):
                        print( self.text )
                        self.zuege.append( self.text )
                        user_eingabe = pygame.event.Event( pygame.USEREVENT+1 )
                        pygame.event.post( user_eingabe )
                        self.next_player()
                    else:
                            Exception("Invalid input")
                    self.text = ''
                elif event.key == pg.K_BACKSPACE:
                    self.text = self.text[ :-1 ]
                else:
                    self.text += event.unicode
                    # Re-render the text.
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