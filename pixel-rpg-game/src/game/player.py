class Player:
    def __init__(self, position=(0, 0), health=100):
        self.position = position
        self.health = health
        self.inventory = []

    def move(self, direction):
        if direction == 'up':
            self.position = (self.position[0], self.position[1] - 1)
        elif direction == 'down':
            self.position = (self.position[0], self.position[1] + 1)
        elif direction == 'left':
            self.position = (self.position[0] - 1, self.position[1])
        elif direction == 'right':
            self.position = (self.position[0] + 1, self.position[1])

    def attack(self, enemy):
        # Placeholder for attack logic
        pass

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0