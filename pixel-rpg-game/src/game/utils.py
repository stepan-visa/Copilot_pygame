def load_image(file_path):
    import pygame
    image = pygame.image.load(file_path)
    return image

def load_sound(file_path):
    import pygame
    sound = pygame.mixer.Sound(file_path)
    return sound

def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))

def distance(point1, point2):
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5