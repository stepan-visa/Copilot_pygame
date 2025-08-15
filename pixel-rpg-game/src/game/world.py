import pygame

class World:
    def __init__(self):
        self.bg_color = (60, 60, 120)  # Simple background color

    def load_map(self, map_file):
        pass

    def render(self, surface):
        surface.fill(self.bg_color)

    def update(self):
        pass