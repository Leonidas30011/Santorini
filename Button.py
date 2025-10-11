import pygame
import pygame.font

class Button:
    def __init__(self, x, y, width, height, text, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text_str = text  # Original-Text speichern
        self.color = color
        self.clicked = False

        
        # Text-Rendering im Konstruktor
        self.font = pygame.font.SysFont("comicsans", 40)
        self.text_surface = self.font.render(text, True, (0, 0, 0))
        self.text_rect = self.text_surface.get_rect(
            center=(self.x + self.width/2, self.y + self.height/2)
        )

    def draw(self, screen):
        # Button-Rechteck zeichnen
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        # Text zeichnen
        screen.blit(self.text_surface, self.text_rect)

    def is_clicked(self, pos):
        if self.x <= pos[0] <= self.x + self.width and self.y <= pos[1] <= self.y + self.height:
            print(f"Button {self.text_str} wurde geklickt")
            return True
        return False

    def set_clicked(self):
        self.clicked = True

    def get_width(self):
        return self.width

